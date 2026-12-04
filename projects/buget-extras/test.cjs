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
                                 "MEGA IMAGE", "POPESCU ION CHIRIE", "CONT ECONOMII", "ENEL ENERGIE", "DIGI ROMANIA", "NETFLIX.COM"]);
    eq("separator cu virgule în ghilimele", r.sep, [3, 3, 3]);
    // Separatorul „;” fără ghilimele, cu mai multe virgule decât „;” pe rând
    const sep2 = await p.evaluate(() => window.__buget.parseCSV("Data;Descriere;Suma\n03.11.2026;PLATA, CARD, KAUFLAND, BUC;-45,00\n04.11.2026;LIDL, SECTOR, 1, RO;-12,00\n").map(r => r.length));
    eq("separator „;” cu multe virgule", sep2, [3, 3, 3]);
    // Antet necunoscut cu coloană de sold: suma ghicită e coloana cu minus, nu soldul
    await p.setInputFiles("#fisier", { name: "sold.csv", mimeType: "text/csv", buffer: Buffer.from("Zi;Text;Betrag;Sold\n03.11.2026;KAUFLAND;-45,00;1.200,00\n04.11.2026;SALARIU;3.000,00;4.155,00\n05.11.2026;LIDL;-20,00;4.135,00\n") });
    await p.waitForSelector("#mapare-band:not([hidden])");
    if (await p.inputValue("#col-suma") !== "2") erori.push("la antet necunoscut, suma ghicită nu e coloana „Betrag”");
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
  console.log(`OK: ${Object.keys(ASTEPTAT.fisiere).length} formate × 2 luni: totaluri, abonamente, comparația cu luna trecută; corecturi ținute minte, export, merge fără stocare; fără cereri în rețea, fără scroll la 375 px.`);
})();
