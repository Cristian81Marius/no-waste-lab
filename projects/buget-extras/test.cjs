// Testele paginii „Bugetul lunii”, pe extrase FICTIVE. Rulează: node test.cjs  (după python3 gen_date_test.py)
const { chromium } = require("playwright");
const path = require("path");
const fs = require("fs");

const AICI = __dirname;
const PAGINA = "file://" + path.join(AICI, "index.html");
const ASTEPTAT = JSON.parse(fs.readFileSync(path.join(AICI, "date_test", "asteptat.json"), "utf8"));
const erori = [];

function compara(ce, avem, vrem) {
  const chei = new Set([...Object.keys(avem), ...Object.keys(vrem)]);
  for (const k of chei) {
    if (Math.abs((avem[k] ?? 0) - (vrem[k] ?? 0)) > 0.005) erori.push(`${ce} / ${k}: pagina ${avem[k]}, așteptat ${vrem[k]}`);
  }
}

(async () => {
  const browser = await chromium.launch();
  for (const [fisier, luni] of Object.entries(ASTEPTAT.fisiere)) {
    const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
    const pageErr = [];
    page.on("pageerror", e => pageErr.push(String(e)));
    await page.goto(PAGINA);
    await page.waitForSelector("#rezultat[data-ready='1']");          // exemplul s-a încărcat
    await page.evaluate(() => document.fonts.ready);
    const cereri = [];
    page.on("request", r => { if (!/^(file|data|blob):/.test(r.url())) cereri.push(r.url()); });

    await page.setInputFiles("#fisier", path.join(AICI, "date_test", fisier));
    if (fisier === "necunoscut.csv") {
      await page.waitForSelector("#mapare-band:not([hidden])");
      await page.selectOption("#col-data", "1");
      await page.selectOption("#col-desc", "2");
      await page.selectOption("#col-suma", "3");
      await page.click("#aplica");
    }
    await page.waitForFunction(() => document.getElementById("rezultat").dataset.ready === "1" && document.getElementById("sursa").textContent.includes(".csv"));
    for (const [luna, vrem] of Object.entries(luni)) {
      await page.selectOption("#luna", luna);
      await page.waitForFunction(l => document.getElementById("rezultat").dataset.luna === l, luna);
      const avem = JSON.parse(await page.getAttribute("#totaluri", "data-json"));
      compara(`${fisier} ${luna}`, avem, vrem);
      // Bara cea mai lungă e categoria cu cele mai mari cheltuieli
      const prima = await page.textContent("#bare .n");
      const maxCat = Object.entries(vrem).filter(([c, v]) => v < 0 && c !== "Transferuri").sort((a, b) => a[1] - b[1])[0][0];
      if (prima !== maxCat) erori.push(`${fisier} ${luna}: prima bară e „${prima}”, trebuia „${maxCat}”`);
    }
    // Plățile care se repetă: toate abonamentele plantate, nicio cumpărătură obișnuită
    const rep = JSON.parse(await page.getAttribute("#repetate", "data-json"));
    const cheie = s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9]+/g, " ").trim();
    const repN = rep.map(cheie);
    for (const ab of ASTEPTAT.abonamente) {
      const k = cheie(ab).split(" ")[0];
      if (!repN.some(r => r.startsWith(k))) erori.push(`${fisier}: abonamentul „${ab}” nu e găsit (găsite: ${rep.join(", ")})`);
    }
    const permise = [...ASTEPTAT.abonamente, ...ASTEPTAT.permise_ca_repetate].map(a => cheie(a).split(" ")[0]);
    for (const r of repN) if (!permise.some(p => r.startsWith(p))) erori.push(`${fisier}: „${r}” e marcat greșit ca plată repetată`);
    // Comparația cu luna trecută (noiembrie față de octombrie), pe categorii de cheltuieli
    await page.selectOption("#luna", "2026-11");
    await page.waitForFunction(() => document.getElementById("rezultat").dataset.luna === "2026-11");
    const dif = JSON.parse(await page.getAttribute("#totaluri", "data-comparatie"));
    const nov = luni["2026-11"], oct = luni["2026-10"], vremDif = {};
    for (const c of new Set([...Object.keys(nov), ...Object.keys(oct)])) {
      if (c === "Venituri" || c === "Transferuri") continue;
      vremDif[c] = Math.round((-(nov[c] || 0) + (oct[c] || 0)) * 100) / 100;
    }
    compara(`${fisier} comparație nov–oct`, dif, vremDif);
    if (cereri.length) erori.push(`${fisier}: cereri în rețea după încărcare: ${cereri.join(", ")}`);
    if (pageErr.length) erori.push(`${fisier}: erori în pagină: ${pageErr.join("; ")}`);
    await page.close();
  }

  // Cazurile-limită găsite la review: sume, date, categorii, numele comerciantului
  {
    const p = await browser.newPage();
    await p.goto(PAGINA);
    await p.waitForSelector("#rezultat[data-ready='1']");
    const r = await p.evaluate(() => {
      const b = window.__buget;
      return {
        sume: ["1.234,56", "-1.234,56", "1,234.56", "12,5", "1.234", "-1.234", "−45,00", "45,00-", "(45,00)", "7200"].map(b.suma),
        date: ["03.11.2026", "3/11/2026", "2026-11-03 10:00", "04.11.26", "2026/11/03", "03 nov 2026", "3 noiembrie 2026", "11/25/2026", "32.01.2026", "2026-11-03T10:00:00Z", "31.02.2026", "10:05:26"].map(b.zi),
        cat: ["DONATIE PAROHIA", "DIGITALNET SRL", "PROFIT CONSULT", "CORAL CAFE", "ATMOSFERA SRL", "FARMACIE TEI", "BOLT FOOD", "MOL ROMANIA 12", "APPLE.COM/BILL", "DONA FARMACIE", "H&M 120", "DR. MAX", "ASOC PROPRIETARI BL 4", "OMV4021 PIPERA", "LIDL0087", "GLOVOAPP"].map(d => b.categorie(d, -10)),
        com: ["Plata la POS non-BT cu card VISA 4111 KAUFLAND BUCURESTI", "Cumparare POS 03/10/2026 PAPETARIA ION", "NETFLIX.COM AMSTERDAM, ref. 2026", "SPOTIFY P2A3B4C5", "Plată la comerciant OMV 4021 PIPERA", "OMV 1180 MILITARI", "BOLT.EU/O/2611", "BOLT.EU/O/2702",
              "Plata la POS non-BT cu card VISA EPOS 21/09/2026 TID:12345678 MEGA IMAGE 0412", "TRANSFER CATRE RO49BTRL0000000000000001 POPESCU ION CHIRIE",
              "TRANSFER CATRE RO12BACX0000000000000002 CONT ECONOMII", "Plata factura 123456 ENEL ENERGIE", "Ordin de plata nr 12 catre DIGI ROMANIA", "REF:ABC123 NETFLIX.COM"].map(b.comerciant),
        sep: b.parseCSV('Data;Descriere;Suma\n03.11.2026;"KAUFLAND, BUCURESTI, SECTOR 3";-45,00\n04.11.2026;"LIDL, SECTOR 1";-12,00\n').map(r => r.length),
      };
    });
    const eq = (ce, a, b) => { if (JSON.stringify(a) !== JSON.stringify(b)) erori.push(`${ce}: ${JSON.stringify(a)} ≠ ${JSON.stringify(b)}`); };
    eq("sume", r.sume, [1234.56, -1234.56, 1234.56, 12.5, 1234, -1234, -45, -45, -45, 7200]);
    eq("date", r.date, ["2026-11-03", "2026-11-03", "2026-11-03", "2026-11-04", "2026-11-03", "2026-11-03", "2026-11-03", null, null, "2026-11-03", null, null]);
    eq("categorii", r.cat, ["Altele", "Altele", "Altele", "Altele", "Altele", "Sănătate", "Restaurante și livrări", "Transport", "Abonamente", "Sănătate", "Cumpărături", "Sănătate", "Utilități", "Transport", "Alimente", "Altele"]);
    eq("comercianți", r.com, ["KAUFLAND BUCURESTI", "PAPETARIA ION", "NETFLIX.COM AMSTERDAM", "SPOTIFY", "OMV", "OMV", "BOLT.EU", "BOLT.EU",
                                 "MEGA IMAGE", "POPESCU ION CHIRIE", "CONT ECONOMII", "ENEL ENERGIE", "DIGI ROMANIA", "NETFLIX.COM"].map(x => x === "BOLT.EU" ? "BOLT.EU/O" : x));
    eq("separator cu virgule în ghilimele", r.sep, [3, 3, 3]);
    // Review runda 4: coduri lipite de nume, „;” în descrierea BT, prefixe, transferuri Revolut, date americane
    const r4 = await p.evaluate(() => {
      const b = window.__buget;
      return {
        com: ["OMV4021 PIPERA", "LIDL0087 PIPERA", "XYZ0012 PIPERA", "MEGAIMAGE0412 BUCURESTI",
              "Plata la POS non-BT cu card VISA;EPOS 02/10/2026 74160000 TID:74160000 EMAG.RO VOLUNTARI RO 251,99 RON valoare tranzactie: 251,99 RON;REF: 1200000",
              "Plata la POS non-BT cu card VISA 4111;KAUFLAND BUCURESTI RO", "Plata la POS non-BT cu card VISA DEBIT 4111 KAUFLAND",
              "Retragere numerar de la ATM BT 1234", "Plata OP inter - canal electronic POPESCU ION CHIRIE",
              "Cumparare POS Nr. card: ****1234 Terminal: KAUFLAND BUCURESTI 1234 Data: 01-11-2026 Autorizare: 123456"].map(d => b.comerciant(d)),
        cat: [["MEGAIMAGE0412 BUCURESTI", -10], ["Top-Up by *1234", 2000], ["Exchanged to EUR", -500], ["To RON Savings", -200],
              ["TRANSFER CATRE RO49BTRL0000000000000001 POPESCU ION CHIRIE", -1500], ["TRANSFER DE LA POPESCU ANA", 300]].map(([d, s]) => b.categorie(d, s)),
        us: [b.zi("11/25/2026", true), b.zi("03/11/2026", true), b.zi("03/11/2026")],
      };
    });
    eq("comercianți (runda 4)", r4.com, ["OMV", "LIDL", "XYZ", "MEGAIMAGE", "EMAG.RO VOLUNTARI RO", "KAUFLAND BUCURESTI RO", "KAUFLAND", "ATM BT", "POPESCU ION CHIRIE", "KAUFLAND BUCURESTI"]);
    eq("categorii (runda 4)", r4.cat, ["Alimente", "Transferuri", "Transferuri", "Transferuri", "Altele", "Venituri"]);
    eq("date lună/zi/an", r4.us, ["2026-11-25", "2026-03-11", "2026-11-03"]);
    // Review runda 5: carduri mascate cu litere, coduri lungi, P2P, ING cu „Beneficiar:”, câmpuri BT cu „;”; economii, top-up, rambursări
    const r5 = await p.evaluate(() => {
      const b = window.__buget;
      const D = [["Plata la POS non-BT cu card VISA 4111XXXXXXXX1234 KAUFLAND", -10], ["Plata la POS non-BT cu card VISA 4111XXXXXXXX1234 LIDL PIPERA", -10],
        ["OP12345 POPESCU ION", -10], ["FT26300ABC ENEL ENERGIE", -10], ["P2P BTPay;POPESCU ANA", -10], ["P2P BTPay;GEORGESCU DAN", -10],
        ["Transfer Home'Bank Beneficiar: POPESCU ION In contul: RO49BTRL0000000000000001 Banca: BTRL Detalii: chirie", -2000],
        ["Plata debit direct Beneficiar: ENEL ENERGIE MUNTENIA In contul: RO11", -150], ["Plata OP intra - canal electronic;POPESCU ION;chirie", -2000],
        ["Transfer către contul de economii", -1000], ["Vodafone Top Up", -20], ["Apple Pay top-up by *1234", 300], ["Refund from eMAG", 450],
        ["Anulare tranzactie POS;EPOS 02/10/2026 74160000 TID:74160000 EMAG.RO VOLUNTARI RO 899,99 RON", 899.99], ["Retur DEDEMAN", 56.8],
        ["Dobândă cont economii", 3.2], ["Constituire depozit", -5000]];
      return D.map(([d, s]) => [b.comerciant(d), b.categorie(d, s)]);
    });
    eq("comercianți (runda 5)", r5.map(x => x[0]).slice(0, 9), ["KAUFLAND", "LIDL PIPERA", "POPESCU ION", "ENEL ENERGIE", "POPESCU ANA", "GEORGESCU DAN", "POPESCU ION", "ENEL ENERGIE MUNTENIA", "POPESCU ION"]);
    eq("categorii (runda 5)", r5.map(x => x[1]).slice(9), ["Transferuri", "Utilități", "Transferuri", "Cumpărături", "Cumpărături", "Cumpărături", "Venituri", "Transferuri"]);
    // Review runda 6: câmpul cu tipul operației BT nu devine numele; carduri mascate cu X; Revolut CARD_REFUND
    const r6 = await p.evaluate(() => {
      const b = window.__buget;
      return ["Plata instant;POPESCU ION;RO49BTRL0000000000000001;chirie;REF: 1", "Plata instant;IONESCU MARIA;RO49BTRL0000000000000002;cadou;REF: 2",
              "Transfer BT Pay;POPESCU ANA;REF: 6", "Plata factura - BT Pay;ENEL ENERGIE MUNTENIA;REF: 8", "Plata la POS non-BT cu card VISA ELECTRON;EPOS 03/11/2026 TID:1234 KAUFLAND BUCURESTI",
              "Plata la POS cu card 4111 XXXX XXXX 1234 KAUFLAND", "Plata la POS cu card XXXXXXXXXXXX1234 LIDL", "Plata KAUFLAND;REF: 1",
              // runda 7: Bolt cursă / Bolt Food, primul câmp cu numele, mască cu cratimă
              "Plata la POS non-BT cu card VISA;EPOS 08/11/2026 74160008 TID:74160008 BOLT.EU/D/2611081930 TALLINN EE 85,00 RON;REF: 9",
              "Plata la POS non-BT cu card VISA;EPOS 09/11/2026 74160009 TID:74160009 BOLT.EU/O/2611091200 TALLINN EE 21,00 RON;REF: 10",
              "Transfer catre POPESCU ION;chirie", "Transfer catre IONESCU MARIA;chirie", "Plata cu card XXXX-XXXX-XXXX-1234 DEDEMAN"].map(d => b.comerciant(d));
    });
    eq("comercianți (runda 6–7)", r6, ["POPESCU ION", "IONESCU MARIA", "POPESCU ANA", "ENEL ENERGIE MUNTENIA", "KAUFLAND BUCURESTI", "KAUFLAND", "LIDL", "KAUFLAND",
                                       "BOLT.EU/D", "BOLT.EU/O", "POPESCU ION", "IONESCU MARIA", "DEDEMAN"]);
    const bolt = await p.evaluate(() => ["BOLT.EU/D/2611081930 TALLINN EE", "BOLT.EU/O/2611091200 TALLINN EE", "FOOD.BOLT.EU/2611 TALLINN", "Transfer intern - canal electronic;Alimentare cont personal"].map(d => window.__buget.categorie(d, -20)));
    eq("Bolt Food / Bolt / transfer intern", bolt, ["Restaurante și livrări", "Transport", "Restaurante și livrări", "Transferuri"]);
    // Runda 8: coduri scurte cu „/” nu sunt mărci; cuvintele de produs ale cardului sunt generice
    const r8 = await p.evaluate(() => ["Plata la POS RRN/331100000001 KAUFLAND", "OP/1234567 POPESCU ION", "Plata la POS non-BT cu card VISA BUSINESS ELECTRON;EPOS 03/11/2026 TID:1 KAUFLAND BUCURESTI", "EMAG*1234567 BUCURESTI"].map(d => window.__buget.comerciant(d)));
    eq("comercianți (runda 8)", r8, ["KAUFLAND", "POPESCU ION", "KAUFLAND BUCURESTI", "EMAG"]);
    await p.setInputFiles("#fisier", { name: "refund.csv", mimeType: "text/csv", buffer: Buffer.from("Type,Completed Date,Description,Amount,Currency,State\nCARD_PAYMENT,2026-11-03 10:00:00,Emag,-300.00,RON,COMPLETED\nCARD_REFUND,2026-11-08 10:00:00,Emag,120.00,RON,COMPLETED\n") });
    await p.waitForFunction(() => document.getElementById("sursa").textContent.includes("refund.csv"));
    const rf = JSON.parse(await p.getAttribute("#totaluri", "data-json"));
    if (rf["Cumpărături"] !== -180 || rf["Venituri"]) erori.push(`Revolut CARD_REFUND: ${JSON.stringify(rf)} (trebuia Cumpărături −180, fără venituri)`);
    // Un rând de total doar cu text nu se lipește de tranzacția de deasupra: e sărit și spus
    await p.setInputFiles("#fisier", { name: "total.csv", mimeType: "text/csv", buffer: Buffer.from("Data;Descriere;Debit;Credit\n06.11.2026;KAUFLAND;45,00;\n07.11.2026;PAPETARIA ION SRL;23,50;\n;Total retrageri numerar si plati;;\n") });
    await p.waitForFunction(() => document.getElementById("sursa").textContent.includes("total.csv"));
    if (!(await p.textContent("#sursa")).includes("Am sărit 1 rând")) erori.push("rândul „Total…” nu e spus ca sărit");
    if (JSON.parse(await p.getAttribute("#totaluri", "data-json"))["Altele"] !== -23.5) erori.push("rândul „Total…” s-a lipit de PAPETARIA (a schimbat categoria)");
    // Separatorul „;” fără ghilimele, cu mai multe virgule decât „;” pe rând
    const sep2 = await p.evaluate(() => window.__buget.parseCSV("Data;Descriere;Suma\n03.11.2026;PLATA, CARD, KAUFLAND, BUC;-45,00\n04.11.2026;LIDL, SECTOR, 1, RO;-12,00\n").map(r => r.length));
    eq("separator „;” cu multe virgule", sep2, [3, 3, 3]);
    // Antet necunoscut cu coloană de sold: suma ghicită e coloana cu minus, nu soldul
    await p.setInputFiles("#fisier", { name: "sold.csv", mimeType: "text/csv", buffer: Buffer.from("Zi;Text;Betrag;Sold\n03.11.2026;KAUFLAND;-45,00;1.200,00\n04.11.2026;SALARIU;3.000,00;4.155,00\n05.11.2026;LIDL;-20,00;4.135,00\n") });
    await p.waitForSelector("#mapare-band:not([hidden])");
    if (await p.inputValue("#col-suma") !== "2") erori.push("la antet necunoscut, suma ghicită nu e coloana „Betrag”");
    // Un fișier nou cu antet necunoscut: cifrele vechi se estompează până alegi coloanele
    if (!(await p.evaluate(() => document.getElementById("rezultat").classList.contains("vechi")))) erori.push("cu panoul de coloane deschis, cifrele fișierului vechi nu sunt estompate");
    // Coloane alese greșit → panoul rămâne, cu mesaj (nu dispare pe datele vechi)
    await p.selectOption("#col-data", "1");
    await p.click("#aplica");
    await p.waitForFunction(() => document.getElementById("mapare-msg").textContent.includes("Nu am putut citi"));
    if (await p.isHidden("#mapare-band")) erori.push("panoul de coloane a dispărut deși nu s-a citit nicio tranzacție");
    // Starea în română, cu diacritice („În așteptare”), e lăsată deoparte și spusă
    await p.setInputFiles("#fisier", { name: "stare.csv", mimeType: "text/csv", buffer: Buffer.from("Completed Date,Description,Amount,Currency,State\n2026-11-03 10:00:00,KAUFLAND 1,-45.00,RON,COMPLETED\n2026-11-04 10:00:00,LIDL 2,-20.00,RON,În așteptare\n") });
    await p.waitForFunction(() => document.getElementById("sursa").textContent.includes("Nu am numărat 1"));
    // Un fișier care nu e CSV: mesaj clar, datele rămân
    await p.setInputFiles("#fisier", { name: "extras.pdf", mimeType: "application/pdf", buffer: Buffer.from("%PDF-1.4\u0000\u0001binar") });
    await p.waitForSelector("#eroare:not([hidden])");
    // Date americane (lună/zi/an) ghicite pe toată coloana și spuse
    await p.setInputFiles("#fisier", { name: "us.csv", mimeType: "text/csv", buffer: Buffer.from("Date,Description,Amount\n11/3/2026,KAUFLAND,-45.00\n11/25/2026,LIDL,-20.00\n") });
    await p.waitForFunction(() => document.getElementById("sursa").textContent.includes("lună/zi/an"));
    if (await p.getAttribute("#rezultat", "data-luna") !== "2026-11") erori.push("datele americane nu sunt citite în noiembrie");
    if (await p.inputValue("#fisier") !== "") erori.push("după citire, câmpul de fișier nu e golit (același fișier nu s-ar mai putea alege din nou)");
    // Rândul în EUR din Revolut e lăsat deoparte și spus
    await p.setInputFiles("#fisier", path.join(AICI, "date_test", "revolut.csv"));
    await p.waitForFunction(() => document.getElementById("sursa").textContent.includes("altă monedă"));
    // Rândul de total din BT e sărit și spus
    await p.setInputFiles("#fisier", path.join(AICI, "date_test", "bt_pos.csv"));
    await p.waitForFunction(() => document.getElementById("sursa").textContent.includes("Am sărit 1 rând"));
    await p.close();
  }

  // Etapa 3: corectezi o categorie → toate plățile la acel comerciant o urmează, iar regula e ținută minte
  {
    const tot = async p => JSON.parse(await p.getAttribute("#totaluri", "data-json"));
    const pregatit = async (p, f) => {
      await p.waitForSelector("#rezultat[data-ready='1']");
      await p.setInputFiles("#fisier", path.join(AICI, "date_test", f));
      await p.waitForFunction(() => document.getElementById("sursa").textContent.includes(".csv"));
      await p.selectOption("#luna", "2026-11");
      await p.waitForFunction(() => document.getElementById("rezultat").dataset.luna === "2026-11");
    };
    const page = await browser.newPage();
    const pe = []; page.on("pageerror", e => pe.push(String(e)));
    await page.goto(PAGINA);
    await page.evaluate(() => { try { localStorage.clear(); } catch {} });
    await pregatit(page, "revolut.csv");
    const inainte = await tot(page);
    const sel = page.locator("#lista tr", { hasText: "PAPETARIA ION" }).first().locator("select.cat");
    await sel.selectOption("Cumpărături");
    await page.waitForFunction(() => !JSON.parse(document.getElementById("totaluri").dataset.json)["Altele"]);
    const dupa = await tot(page);
    const asteptatCump = Math.round((inainte["Cumpărături"] + inainte["Altele"]) * 100) / 100;
    if (Math.abs(dupa["Cumpărături"] - asteptatCump) > 0.005) erori.push(`corectură: Cumpărături ${dupa["Cumpărături"]}, așteptat ${asteptatCump}`);
    // Exportul: antet + câte un rând pe tranzacție, cu categoria nouă
    const exp = await page.inputValue("#export");
    const nrRanduri = await page.locator("#lista tr").count();
    if (!exp.startsWith("Data,Descriere,Categorie,Suma\n") || exp.split("\n").length - 1 !== nrRanduri) erori.push("exportul CSV nu are antetul sau numărul de rânduri bun");
    if (!/PAPETARIA ION[^\n]*,Cumpărături,/.test(exp)) erori.push("exportul nu are categoria corectată");
    // După reîncărcare, regula se aplică din nou
    await page.reload();
    await pregatit(page, "revolut.csv");
    const reinc = await tot(page);
    if (reinc["Altele"] || Math.abs(reinc["Cumpărături"] - asteptatCump) > 0.005) erori.push(`după reîncărcare regula nu s-a aplicat: ${JSON.stringify(reinc)}`);
    // „Uită corecturile” (cu confirmare: două apăsări)
    await page.click("#uita"); await page.click("#uita");
    await page.waitForFunction(() => !!JSON.parse(document.getElementById("totaluri").dataset.json)["Altele"]);
    if (pe.length) erori.push("erori în pagină la corecturi: " + pe.join("; "));
    await page.close();

    // Pe formatul BT, corectura din octombrie se aplică și în noiembrie (cheia nu include prefixul sau data)
    const bt = await browser.newPage();
    await bt.goto(PAGINA);
    await bt.evaluate(() => { try { localStorage.clear(); } catch {} });
    await pregatit(bt, "bt_pos.csv");
    await bt.selectOption("#luna", "2026-10");
    await bt.waitForFunction(() => document.getElementById("rezultat").dataset.luna === "2026-10");
    await bt.locator("#lista tr", { hasText: "PAPETARIA ION" }).first().locator("select.cat").selectOption("Cumpărături");
    await bt.selectOption("#luna", "2026-11");
    await bt.waitForFunction(() => document.getElementById("rezultat").dataset.luna === "2026-11");
    if ((await tot(bt))["Altele"]) erori.push("formatul BT: corectura din octombrie nu s-a aplicat în noiembrie");
    const topBt = await bt.locator("#top li").count();
    if (topBt < 5) erori.push("formatul BT: „Unde ai cheltuit cel mai mult” are prea puțini comercianți (prefixul băncii nu e scos)");
    await bt.evaluate(() => { try { localStorage.clear(); } catch {} });
    await bt.close();

    // Fără stocare în browser (de exemplu modul privat): pagina merge, doar fără memorie
    const fara = await browser.newPage();
    const pe2 = []; fara.on("pageerror", e => pe2.push(String(e)));
    await fara.addInitScript(() => Object.defineProperty(window, "localStorage", { get() { throw new Error("stocare blocată"); } }));
    await fara.goto(PAGINA);
    await pregatit(fara, "revolut.csv");
    await fara.locator("#lista tr", { hasText: "PAPETARIA ION" }).first().locator("select.cat").selectOption("Cumpărături");
    await fara.waitForFunction(() => !JSON.parse(document.getElementById("totaluri").dataset.json)["Altele"]);
    const mesaj = await fara.textContent("#stare-reguli");
    if (!mesaj.includes("nu mă lasă")) erori.push("fără stocare, pagina nu spune că nu poate ține minte corectura");
    if (pe2.length) erori.push("erori în pagină fără stocare: " + pe2.join("; "));
    await fara.close();
  }

  // Review runda 4: corectura unui comerciant nu mută alți comercianți cu același oraș; comparația folosește totalul net
  {
    const p = await browser.newPage();
    await p.goto(PAGINA);
    await p.evaluate(() => { try { localStorage.clear(); } catch {} });
    await p.waitForSelector("#rezultat[data-ready='1']");
    const tot = async () => JSON.parse(await p.getAttribute("#totaluri", "data-json"));
    const incarcaText = async (nume, text) => {
      await p.setInputFiles("#fisier", { name: nume, mimeType: "text/csv", buffer: Buffer.from(text) });
      await p.waitForFunction(n => document.getElementById("sursa").textContent.includes(n), nume);
    };
    await incarcaText("coliziune.csv", "Data;Descriere;Suma\n03.11.2026;OMV4021 PIPERA;-300,00\n04.11.2026;LIDL0087 PIPERA;-150,00\n05.11.2026;XYZ0012 PIPERA;-40,00\n03.10.2026;OMV4021 PIPERA;-280,00\n");
    await p.locator("#lista tr", { hasText: "XYZ0012" }).first().locator("select.cat").selectOption("Cumpărături");
    await p.waitForFunction(() => !JSON.parse(document.getElementById("totaluri").dataset.json)["Altele"]);
    const col = await tot();
    if (col["Transport"] !== -300 || col["Alimente"] !== -150 || col["Cumpărături"] !== -40) erori.push(`corectura XYZ a mutat și alți comercianți: ${JSON.stringify(col)}`);
    await incarcaText("rambursare.csv", "Data;Descriere;Suma\n03.10.2026;PAPETARIA ION;-500,00\n20.10.2026;PAPETARIA ION;100,00\n03.11.2026;PAPETARIA ION;-400,00\n");
    await p.locator("#lista tr", { hasText: "PAPETARIA" }).first().locator("select.cat").selectOption("Cumpărături");
    await p.waitForFunction(() => document.getElementById("stare-reguli").textContent.includes("PAPETARIA"));
    const cmp = JSON.parse(await p.getAttribute("#totaluri", "data-comparatie"));
    if (cmp["Cumpărături"] !== 0) erori.push(`comparația cu o rambursare: ${JSON.stringify(cmp)} (trebuia 0: 400 net în ambele luni)`);
    if (!(await p.textContent("#titlu-luna")).includes("cât în octombrie")) erori.push("titlul nu spune că noiembrie e cât octombrie (net)");
    // Revolut: alimentările, schimbul valutar și economiile nu sunt venituri sau cheltuieli, ci apar separat
    await p.setInputFiles("#fisier", path.join(AICI, "date_test", "revolut.csv"));
    await p.waitForFunction(() => document.getElementById("sursa").textContent.includes("revolut.csv"));
    const cifre = await p.textContent("#cifre");
    if (!cifre.includes("Mutat în alte conturi") || !cifre.includes("Adus din alte conturi")) erori.push("Revolut: lipsesc „Mutat în” / „Adus din alte conturi”");
    // Butonul de fișier se poate folosi de la tastatură (câmpul nu e ascuns cu „hidden”)
    if (await p.evaluate(() => document.getElementById("fisier").hidden || getComputedStyle(document.getElementById("fisier")).display === "none")) erori.push("câmpul de fișier nu se poate atinge de la tastatură");
    await p.evaluate(() => { try { localStorage.clear(); } catch {} });
    await p.close();
  }

  // Lățimea de telefon: fără scroll orizontal; captură pentru ochi
  const tel = await browser.newPage({ viewport: { width: 375, height: 800 } });
  await tel.goto(PAGINA);
  await tel.waitForSelector("#rezultat[data-ready='1']");
  const lat = await tel.evaluate(() => document.documentElement.scrollWidth);
  if (lat > 375) erori.push(`la 375 px pagina are ${lat} px lățime (scroll orizontal)`);
  if (process.argv.includes("--capturi")) {
    await tel.screenshot({ path: path.join(AICI, "captura-375.png"), fullPage: false });
    const lap = await browser.newPage({ viewport: { width: 1280, height: 900 } });
    await lap.goto(PAGINA);
    await lap.waitForSelector("#rezultat[data-ready='1']");
    await lap.screenshot({ path: path.join(AICI, "captura-1280.png") });
  }
  await browser.close();

  if (erori.length) { console.log(erori.map(e => "EȘUAT: " + e).join("\n")); process.exit(1); }
  console.log(`OK: ${Object.keys(ASTEPTAT.fisiere).length} formate × 2 luni: totaluri, abonamente, comparația cu luna trecută; corecturi ținute minte (fără să mute alți comercianți), export, merge fără stocare; date americane, transferuri Revolut; fără cereri în rețea, fără scroll la 375 px.`);
})();
