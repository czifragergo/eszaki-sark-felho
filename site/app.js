"use strict";
const statusNames = { erkezett: "Beérkezett", csomagolas: "Csomagolás", szanra_var: "Szánra vár", uton: "Úton", kezbesitve: "Kézbesítve" };
let ajandekok = [];
const $ = (selector) => document.querySelector(selector);
function safeText(value) { return String(value ?? ""); }
function drawTable() {
  // FELADAT 4: a két szűrőt itt kell majd ténylegesen működésbe hozni.
  const filtered = ajandekok; // TODO: searchInput és statusFilter szerinti .filter()
  const body = $("#tableBody");
  body.replaceChildren();
  for (const gift of filtered) {
    const tr = document.createElement("tr");
    const fields = [gift.id, gift.cel, gift.ajandek];
    for (const val of fields) { const td = document.createElement("td"); td.textContent = safeText(val); tr.append(td); }
    const statusTd = document.createElement("td"); const badge = document.createElement("span");
    badge.className = `status s-${gift.status}`; badge.textContent = statusNames[gift.status] || "Ismeretlen";
    statusTd.append(badge); tr.append(statusTd);
    const dateTd = document.createElement("td"); dateTd.textContent = safeText(gift.frissitve); tr.append(dateTd); body.append(tr);
  }
  if (!filtered.length) { const tr=document.createElement("tr"); const td=document.createElement("td");td.colSpan=5;td.textContent="Nincs megjeleníthető ajándék.";tr.append(td);body.append(tr); }
  $("#totalCount").textContent=String(ajandekok.length);
  $("#onRoadCount").textContent=String(ajandekok.filter(g=>g.status==="uton").length);
  $("#deliveredCount").textContent=String(ajandekok.filter(g=>g.status==="kezbesitve").length);
  $("#statusMessage").textContent=`${filtered.length} ajándék megjelenítve`;
}
async function loadGifts() {
  try { const r=await fetch(`./data/ajandekok.json?v=${Date.now()}`, {cache:"no-store"});
    if(!r.ok) throw new Error(`HTTP ${r.status}`); const data=await r.json();
    if(!Array.isArray(data)) throw new Error("A JSON gyökérnek tömbnek kell lennie.");
    ajandekok=data;drawTable();
  } catch(e) { $("#statusMessage").textContent=`Adatbetöltési hiba: ${e.message}`; }
}
window.addEventListener("DOMContentLoaded",()=>{
  $("#refreshBtn").addEventListener("click",loadGifts);
  // TODO (4. modul): addEventListener input/change → drawTable()
  // TODO (4. modul): exportBtn esemény JSON-letöltéshez
  loadGifts();
});
