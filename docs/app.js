"use strict";
/* Python Hotel - web verzija. Podaci dolaze iz data.js (generise ga build_web_data.py). */

const { lessons: LESSONS, quiz: QUIZ, code: CODE, topics: TOPICS } = window.HOTEL_DATA;
const LEVELS = 12;
const UNLOCK_ALL = true;        // namerno: svi spratovi otkljucani; konfete tek kad se zavrse svi
const LENIENT_NUMBERS = true;   // 20 i 20.0 se racunaju kao isti output (vidi sameOutput)
const DEFAULT_MODEL = "gemini-3.1-flash-lite";

const $ = (id) => document.getElementById(id);
const store = {
  get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch { return d; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* privatni mod */ } },
};

/* ---------------- progres ---------------- */
const progress = {
  // v2: spratovi su prenumerisani, pa se stari napredak ne racuna
  solved: new Set(store.get("pyhotel.solved.v2", [])),
  pet: store.get("pyhotel.pet", null),   // [sprat, "cat" ili "dog"]
  mark(f, l) {   // kad je zavrsen ceo sprat, na njega dolazi pas ili macka (50/50), a sa prethodnog odlazi
    const before = this.doneCount(f);
    this.solved.add(`${f}-${l}`);
    if (before < LEVELS && this.doneCount(f) >= LEVELS) this.setPet(f);
    store.set("pyhotel.solved.v2", [...this.solved].sort());
  },
  setPet(f) { this.pet = [f, Math.random() < 0.5 ? "cat" : "dog"]; store.set("pyhotel.pet", this.pet); },
  // ljubimac ostaje ako je njegov sprat zavrsen; inace ide na najvisi zavrsen sprat (uvoz, stariji napredak)
  checkPet() {
    const p = this.pet;
    if (Array.isArray(p) && ["cat", "dog"].includes(p[1]) && this.doneCount(p[0]) >= LEVELS) return;
    this.pet = null;
    for (let f = LESSONS.length; f >= 1; f--) if (this.doneCount(f) >= LEVELS) return this.setPet(f);
  },
  is(f, l) { return this.solved.has(`${f}-${l}`); },
  // isti fajl koji pravi i cita desktop verzija (progress.py)
  exportText() { return JSON.stringify({ app: "pyhotel", solved: [...this.solved].sort() }, null, 1); },
  importText(text) {   // vraca broj novih nivoa, ili null ako fajl ne valja
    let d;
    try { d = JSON.parse(text); } catch { return null; }
    if (!d || d.app !== "pyhotel" || !Array.isArray(d.solved)) return null;
    let added = 0;
    for (let f = 1; f <= LESSONS.length; f++) for (let l = 1; l <= LEVELS; l++)
      if (d.solved.includes(`${f}-${l}`) && !this.is(f, l)) { this.solved.add(`${f}-${l}`); added++; }
    if (added) { store.set("pyhotel.solved.v2", [...this.solved].sort()); this.checkPet(); }
    return added;
  },
  doneCount(f) { let n = 0; while (n < LEVELS && this.is(f, n + 1)) n++; return n; },
};

progress.checkPet();

/* ---------------- tabovi ---------------- */
function showTab(name) {
  document.querySelectorAll("#tabs button").forEach((b) => b.classList.toggle("on", b.dataset.tab === name));
  document.querySelectorAll(".page").forEach((p) => p.classList.toggle("on", p.id === "page-" + name));
  if (name === "play") hotel.draw();
}
document.querySelectorAll("#tabs button").forEach((b) => b.addEventListener("click", () => {
  // PLAY dok je vec otvoren vraca na hotel; iz drugog taba vraca tamo gde se stalo
  if (b.dataset.tab === "play" && b.classList.contains("on")) { goHotel(); hotel.toGround(); }
  showTab(b.dataset.tab);
}));

function showView(page, id) {
  document.querySelectorAll(`#page-${page} .view`).forEach((v) => (v.hidden = v.id !== id));
}

function goHotel() { showView("play", "v-hotel"); hotel.draw(); }

/* ---------------- lectures ---------------- */
const BOOK_BASE = "https://dazdejkovic.github.io/OI_25_jb1/";
let chapterNo = 0;
$("topics").innerHTML = TOPICS.map((s) =>
  `<div class="topic-h">${esc(s.title)}</div>` + s.items.map((t) =>
    `<a class="topic${chapterNo === 0 ? " book" : ""}" href="${BOOK_BASE}${esc(t.file)}" target="_blank" rel="noopener">${chapterNo++}&nbsp;&nbsp;&nbsp;${esc(t.title)}</a>`
  ).join("")
).join("");
$("cover").onclick = () => showView("lectures", "v-toc");
$("tocBack").onclick = () => showView("lectures", "v-cover");
$("topics").addEventListener("click", (e) => { const a = e.target.closest(".topic"); if (a) a.classList.add("seen"); });

function esc(s) {
  return String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

/* ---------------- pozadina (nebo, zvezde, oblaci) ---------------- */
const sky = (() => {
  const c = $("sky"), x = c.getContext("2d");
  let tick = 0;
  const STARS = [[20, 30, 2], [90, 80, 2], [160, 20, 3], [60, 140, 2], [210, 110, 2]];
  const CLOUDS = [[70, 1.0, 0], [230, 0.7, 380]];
  function draw() {
    const dpr = window.devicePixelRatio || 1, w = innerWidth, h = innerHeight;
    if (c.width !== Math.round(w * dpr) || c.height !== Math.round(h * dpr)) { c.width = Math.round(w * dpr); c.height = Math.round(h * dpr); }
    x.setTransform(dpr, 0, 0, dpr, 0, 0);
    const g = x.createLinearGradient(0, 0, 0, h);
    g.addColorStop(0, "#2d4f80"); g.addColorStop(0.55, "#4672a8"); g.addColorStop(1, "#7fa6d4");
    x.fillStyle = g; x.fillRect(0, 0, w, h);
    x.fillStyle = "rgba(255,255,255,0.55)";
    for (let ty = 0; ty < h + 170; ty += 170) for (let tx = 0; tx < w + 240; tx += 240)
      for (const [sx, sy, s] of STARS) x.fillRect(tx + sx, ty + sy, s, s);
    x.fillStyle = "#d4e4f7";
    for (const [cy, k, phase] of CLOUDS) {
      const cx = ((tick + phase) % (w + 240)) - 120;
      for (const [ox, oy] of [[0, 0], [16, -12], [32, 0], [-8, 8]])
        x.fillRect(Math.floor(cx + ox * k), Math.floor(cy + oy * k), Math.floor(64 * k), Math.floor(16 * k));
    }
  }
  draw();
  addEventListener("resize", draw);
  if (!matchMedia("(prefers-reduced-motion: reduce)").matches)
    setInterval(() => { if (!document.hidden) { tick++; draw(); } }, 60);
})();

/* ---------------- hotel ---------------- */
const hotel = (() => {
  const canvas = $("hotel"), ctx = canvas.getContext("2d");
  const DARK = "#0d1828", BRICK = "#b5523b", BRICK_D = "#8a3b2a", ROOF_BG = "#8a3b2a", LEDGE = "#5c2a1e";
  const SIGN_BG = "#7d9cc4", SIGN_HI = "#101826", INK = "#101826";
  const W = 320, BX = 32, BW = 256, FLOOR_H = 96;
  const TOP = 100, ANT_H = 22, SIGN_H = 62, SIGN_W = 190, ROOF_H = 20, LOBBY_H = 112;
  const n = LESSONS.length;
  const yAnt = TOP, ySign = TOP + ANT_H - 2, yRoof = ySign + SIGN_H - 4, yFloors = yRoof + ROOF_H;
  const yLobby = yFloors + n * FLOOR_H, H = yLobby + LOBBY_H;
  const logo = new Image(); logo.src = "assets/python_logo.png"; logo.onload = () => draw();
  let confetti = [], tick = 0, doorHover = false, caseHover = null;
  const CASES = {   // kofer: x, boja, svetla ivica, boja strelice
    EXPORT: [20, "#8a5a2b", "#b57a3f", "#6bd16b"], IMPORT: [210, "#2f6f8f", "#4f97b8", "#ffd43b"],
  };

  const fr = (x, y, w, h, c) => { ctx.fillStyle = c; ctx.fillRect(Math.floor(x), Math.floor(y), Math.floor(w), Math.floor(h)); };
  const floorDone = (i) => progress.doneCount(i + 1) >= LEVELS;
  const allDone = () => { const f = Object.keys(CODE).map((k) => +k - 1); return f.length > 0 && f.every(floorDone); };
  const floorState = (i) => floorDone(i) ? "done" : (UNLOCK_ALL || [...Array(i).keys()].every(floorDone) ? "cur" : "locked");

  function setup() {
    const dpr = window.devicePixelRatio || 1;
    canvas.width = W * dpr; canvas.height = H * dpr;
    canvas.style.width = W + "px"; canvas.style.height = H + "px";
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.imageSmoothingEnabled = true;
  }

  function elide(text, maxW) {
    if (ctx.measureText(text).width <= maxW) return text;
    while (text.length > 1 && ctx.measureText(text + "…").width > maxW) text = text.slice(0, -1);
    return text + "…";
  }

  function doorRect() { return { x: W / 2 - 32, y: yLobby + 36, w: 64, h: 72 }; }

  function paintTop(cx) {
    fr(cx - 3, yAnt, 6, ANT_H, DARK);
    const rx = cx - 136, ry = yRoof;
    fr(rx, ry, 272, ROOF_H, DARK); fr(rx + 4, ry + 4, 264, ROOF_H - 8, ROOF_BG);
    const lx = cx - 144;
    fr(lx, ry + 10, 288, 10, DARK); fr(lx + 4, ry + 10, 280, 6, LEDGE);
    const x = cx - SIGN_W / 2, y = ySign;
    fr(x + 6, y + 6, SIGN_W, SIGN_H, DARK); fr(x, y, SIGN_W, SIGN_H, DARK);
    fr(x + 4, y + 4, SIGN_W - 8, SIGN_H - 8, SIGN_HI); fr(x + 7, y + 7, SIGN_W - 14, SIGN_H - 14, SIGN_BG);
    if (logo.complete && logo.naturalWidth) ctx.drawImage(logo, x + 18, y + (SIGN_H - 36) / 2, 36, 36);
    ctx.font = '16px "Press Start 2P"'; ctx.textAlign = "left"; ctx.textBaseline = "alphabetic";
    const tx = x + 18 + 36 + 12, ty = y + SIGN_H / 2 + 8;
    ctx.fillStyle = DARK; ctx.fillText("PYTHON", tx + 3, ty + 3);
    ctx.fillStyle = "#fff"; ctx.fillText("PYTHON", tx, ty);
  }

  function paintFloor(y, i) {
    const st = floorState(i), x = BX;
    fr(x, y, BW, FLOOR_H, BRICK);
    for (let by = 0; by < FLOOR_H; by += 16) fr(x, y + by, BW, 4, BRICK_D);
    for (let k = 0, by = 0; by < FLOOR_H; by += 32, k++)
      for (let bx = (k % 2) * 32; bx < BW; bx += 64) fr(x + bx, y + by, 4, 32, BRICK_D);
    if (st === "locked") { ctx.fillStyle = "rgba(0,0,0,0.27)"; ctx.fillRect(x, y, BW, FLOOR_H); }
    fr(x, y, 4, FLOOR_H, DARK); fr(x + BW - 4, y, 4, FLOOR_H, DARK); fr(x, y + FLOOR_H - 4, BW, 4, DARK);
    for (const wx of [28, 106, 184]) {
      const X = x + wx, Y = y + 23;
      let fill = "#ffd43b", shade = "#e0a800", hi = "#fff3a8";
      if (st === "locked") { fill = "#243246"; shade = "#1a2433"; hi = null; }
      fr(X, Y, 44, 50, DARK); fr(X + 4, Y + 4, 36, 42, fill);
      if (hi) { fr(X + 4, Y + 4, 36, 4, hi); fr(X + 4, Y + 4, 4, 42, hi); }
      fr(X + 4, Y + 38, 36, 8, shade); fr(X + 20, Y, 4, 50, DARK);
    }
  }

  function paintPlate(y, i) {
    const st = floorState(i);
    ctx.font = '8px "Press Start 2P"'; ctx.textAlign = "center"; ctx.textBaseline = "middle";
    const txt = elide(`${i + 1}. ${LESSONS[i]}`, BW - 60);
    const bw = Math.ceil(ctx.measureText(txt).width) + 24, bh = 30;
    const bx = Math.floor(W / 2 - bw / 2), by = y - 4;
    const color = { cur: "#ffd43b", done: "#6bd16b", locked: "#8b8f98" }[st];
    fr(bx + 3, by + 3, bw, bh, DARK); fr(bx, by, bw, bh, DARK); fr(bx + 4, by + 4, bw - 8, bh - 8, color);
    ctx.fillStyle = INK; ctx.fillText(txt, bx + bw / 2, by + bh / 2 + 1);
    const badge = `${progress.doneCount(i + 1)}/${LEVELS}`;
    const bw2 = Math.ceil(ctx.measureText(badge).width) + 12;
    const bx2 = BX + BW - 4 - 8 - bw2, by2 = y + FLOOR_H - 4 - 6 - 18;
    fr(bx2, by2, bw2, 18, DARK);
    ctx.fillStyle = "#fff"; ctx.fillText(badge, bx2 + bw2 / 2, by2 + 10);
    if (progress.pet && progress.pet[0] === i + 1) paintPet(bx, by, progress.pet[1]);
  }

  // Pas ili macka na tabli poslednjeg zavrsenog sprata (isto kao _paint_pet u hotel.py)
  // telo, dva polozaja repa i boje; jedan znak je 2x2 piksela
  const PETS = {
    cat: [["..D......D..", ".DaD....DaD.", ".DpaDDDDapD.", ".DaaaaaaaaD.", ".DaeaaaaeaD.", ".DaaappaaaD.", "..DawwwwaD..", "..DDaaaaDD..", ".DaaaaaaaaD.", ".DaabaabaaD.", ".DaaaaaaaaD.", ".DawwDDwwaD.", "..DDDDDDDD.."],
      [[".DD.", "DaaD", ".DaD", ".DaD", "DaaD", "aaD.", "DD.."], ["DD..", "aaD.", "DaaD", ".DaD", "DaaD", "aaD.", "DD.."]],
      {"D": "#0d1828", "a": "#aab3c2", "b": "#7c8698", "w": "#ffffff", "p": "#ff9db5", "e": "#2f8f4e"}],
    dog: [["...DDDDDD...", ".DDaaaaaaDD.", "DbbaaaaaabbD", "DbbaeaaeabbD", "DbbaaaaaabbD", "DbDawDDwaDbD", ".D.DwppwD.D.", "...DDaaDD...", "..DaaaaaaD..", ".DaaaaaaaaD.", ".DaawwwwaaD.", ".DawwDDwwaD.", "..DDDDDDDD.."],
      [["....", ".DD.", "DaaD", "DaaD", "aaD.", "aD..", "D..."], ["....", "....", ".DDD", "DaaD", "aaaD", "aDD.", "D..."]],
      {"D": "#0d1828", "a": "#f0d9a8", "b": "#8a5a2b", "w": "#ffffff", "p": "#ff7f9a", "e": "#101826"}],
  };
  function paintPet(bx, by, kind) {
    const [body, tails, colors] = PETS[kind], x = Math.max(BX + 74, bx + 2), y0 = by - body.length * 2;
    for (const [rows, dx, dy] of [[tails[Math.floor(tick / 16) % 2], 10, 6], [body, 0, 0]])
      rows.forEach((row, r) => [...row].forEach((ch, c) => { if (ch !== ".") fr(x + (c + dx) * 2, y0 + (r + dy) * 2, 2, 2, colors[ch]); }));
  }

  function paintLobby(cx) {
    const lx = cx - 152, ly = yLobby;
    fr(lx, ly, 304, LOBBY_H, DARK); fr(lx + 4, ly + 4, 296, LOBBY_H - 8, "#7a3322");
    fr(lx - 4, ly, 312, 12, DARK); fr(lx, ly + 4, 304, 4, LEDGE);
    ctx.font = '8px "Press Start 2P"'; ctx.textAlign = "center"; ctx.textBaseline = "alphabetic";
    ctx.fillStyle = "#000"; ctx.fillText("CODE LAB", cx + 2, ly + 34 + 2);
    ctx.fillStyle = "#ffd43b"; ctx.fillText("CODE LAB", cx, ly + 34);
    const d = doorRect();
    fr(d.x, d.y, 64, 72, DARK); fr(d.x + 4, d.y + 4, 56, 64, doorHover ? "#34506f" : "#243246");
    for (const [rx, ry, rw, rh] of [[4, 4, 56, 4], [4, 64, 56, 4], [4, 4, 4, 64], [56, 4, 4, 64]])
      fr(d.x + rx, d.y + ry, rw, rh, "#ffd43b");
    fr(d.x + 46, d.y + 40, 6, 6, "#ffd43b");
    Object.keys(CASES).forEach(paintCase);
  }

  // Koferi: EXPORT levo od vrata, IMPORT desno; strelica pokazuje da li napredak izlazi ili ulazi
  const caseRect = (name) => ({ x: CASES[name][0], y: yLobby + 58, w: 90, h: 50 });
  function paintCase(name) {
    const [, color, light, arrow] = CASES[name], r = caseRect(name), over = caseHover === name;
    const x = r.x, y = r.y - (over ? 3 : 0);
    fr(x + 31, y - 8, 28, 10, DARK); fr(x + 35, y - 4, 20, 6, "#7a3322");   // drska
    fr(x, y, 90, 50, DARK); fr(x + 4, y + 4, 82, 42, color); fr(x + 4, y + 4, 82, 4, light);
    for (const [cx, cy] of [[4, 4], [78, 4], [4, 38], [78, 38]]) fr(x + cx, y + cy, 8, 8, "#d9b45b");   // metalni uglovi
    fr(x + 9, y + 11, 72, 28, DARK); fr(x + 11, y + 13, 68, 24, over ? "#fff3c4" : "#f4e9c8");
    ctx.font = '8px "Press Start 2P"'; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillStyle = INK;
    ctx.fillText(name, x + 45, y + 20); ctx.fillText("PROGRESS", x + 45, y + 32);
    const bob = Math.floor(tick / 6) % 3, up = name === "EXPORT", ay = y - 24 + (up ? -bob : bob);
    for (let k = 0; k < 4; k++)   // vrh strelice, pa telo
      fr(x + 45 - (k + 1) * 2, ay + (up ? k : 9 - k) * 2 - (up ? 0 : 6), (k + 1) * 4, 2, arrow);
    fr(x + 43, ay + (up ? 8 : -2), 4, 8, arrow);
  }

  // Trava: cvece na vetru
  function paintGround() {
    const c = $("ground"), g = c.getContext("2d"), dpr = window.devicePixelRatio || 1, w = c.clientWidth, h = c.clientHeight;
    if (c.width !== Math.round(w * dpr) || c.height !== Math.round(h * dpr)) { c.width = Math.round(w * dpr); c.height = Math.round(h * dpr); }
    g.setTransform(dpr, 0, 0, dpr, 0, 0);
    const f = (x, y, fw, fh, col) => { g.fillStyle = col; g.fillRect(Math.floor(x), Math.floor(y), fw, fh); };
    f(0, 0, w, h, "#3d8f3d"); f(0, 4, w, 8, "#56b356"); f(0, 0, w, 4, DARK);
    for (let k = 0, x = 18; x < w; k++, x += 46) {
      const y = 22 + k * 17 % 26, sway = (Math.floor(tick / 10) + k) % 4 < 2 ? 1 : 0;
      f(x + 2, y + 6, 2, 8, "#2c6b2c"); f(x + sway, y, 6, 6, ["#ffffff", "#ffb3c7", "#ffe066"][k % 3]);
      f(x + 2 + sway, y + 2, 2, 2, "#e0a800");
    }
  }

  const visible = () => $("page-play").classList.contains("on") && !$("v-hotel").hidden;

  // Crta deo hotela koji je na ekranu (all = ceo), da animacija ne trosi bateriju na skrivene spratove
  function draw(all = true) {
    if (!visible()) return;
    if (!canvas.width) setup();
    const s = $("hotelScroll");
    const top = all ? 0 : Math.max(0, s.scrollTop - 20), bottom = all ? H : Math.min(H, s.scrollTop + s.clientHeight + 20);
    if (bottom > top) {
      ctx.save();
      ctx.beginPath(); ctx.rect(0, top, W, bottom - top); ctx.clip();
      ctx.clearRect(0, top, W, bottom - top);
      const cx = W / 2, rows = [];
      for (let r = 0; r < n; r++) { const y = yFloors + r * FLOOR_H; if (y < bottom + 12 && y + FLOOR_H > top - 12) rows.push([y, n - 1 - r]); }
      if (top < yFloors + 4) paintTop(cx);
      for (const [y, i] of rows) paintFloor(y, i);
      for (const [y, i] of rows) paintPlate(y, i);
      if (bottom > yLobby - 20) paintLobby(cx);
      for (const [x, y, , , color, size] of confetti) fr(x, y, size, size, color);
      ctx.restore();
    }
    if (all || s.scrollTop + s.clientHeight > H) paintGround();
  }

  function stepConfetti() {
    if (tick % 85 === 0 && allDone()) {
      const cx = W / 2, cols = ["#ffd43b", "#d6336c", "#4b8bbe", "#6bd16b", "#ffffff", "#ff7a1a"];
      for (const [sx, dir] of [[cx - SIGN_W / 2, -1], [cx + SIGN_W / 2, 1]])
        for (let i = 0; i < 24; i++)
          confetti.push([sx, ySign, dir * (0.5 + Math.random() * 3.5), -4 - Math.random() * 5,
            cols[Math.floor(Math.random() * cols.length)], Math.random() < 0.5 ? 4 : 6]);
    }
    if (!confetti.length) return false;
    for (const c of confetti) { c[0] += c[2]; c[1] += c[3]; c[3] += 0.35; }
    confetti = confetti.filter((c) => c[1] < ySign + 260);
    return true;
  }
  // konfete idu na svaki korak, a cvece i strelice na koferima na svaki drugi (oko 8 slika u sekundi)
  const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
  let frames = 0;
  setInterval(() => {
    if (document.hidden || !visible()) return;
    frames++;
    if (!still) tick = frames;
    if (!still && (stepConfetti() || tick % 2 === 0)) draw(false);
  }, 60);

  function pos(ev) {
    const r = canvas.getBoundingClientRect();
    return { x: (ev.clientX - r.left) * (W / r.width), y: (ev.clientY - r.top) * (H / r.height) };
  }
  function floorAt(p) {
    if (p.x < BX || p.x >= BX + BW || p.y < yFloors) return null;
    const r = Math.floor((p.y - yFloors) / FLOOR_H);
    return r < n ? n - 1 - r : null;
  }
  const inside = (p, d) => p.x >= d.x && p.x < d.x + d.w && p.y >= d.y && p.y < d.y + d.h;
  const inDoor = (p) => inside(p, doorRect());
  const caseAt = (p) => Object.keys(CASES).find((name) => inside(p, caseRect(name))) || null;

  let noteTimer;
  function showNote(text) {
    $("hotelNote").textContent = text; $("hotelNote").hidden = false;
    clearTimeout(noteTimer);
    noteTimer = setTimeout(() => ($("hotelNote").hidden = true), Math.max(4000, text.length * 90));   // duza poruka stoji duze
  }
  async function openCase(name) {
    if (name === "IMPORT") return $("progressInput").click();
    const msg = await saveFile("python_hotel_progress.json", progress.exportText(), "application/json");
    if (msg) showNote(msg);
  }
  $("progressInput").onchange = async (ev) => {
    const f = ev.target.files[0];
    if (!f) return;
    const text = f.size < 1e6 ? await f.text().catch(() => "") : "";
    ev.target.value = "";
    const added = progress.importText(text);
    showNote(added === null ? "Ovo nije fajl sa napretkom." : added ? `Dodato rešenih nivoa: ${added}` : "Nema novih nivoa.");
    draw();
  };

  canvas.addEventListener("mousemove", (ev) => {
    const p = pos(ev), over = inDoor(p), i = floorAt(p), bag = caseAt(p);
    canvas.style.cursor = over || bag || (i !== null && floorState(i) !== "locked") ? "pointer" : (i !== null ? "not-allowed" : "default");
    if (over !== doorHover || bag !== caseHover) { doorHover = over; caseHover = bag; draw(false); }
  });
  canvas.addEventListener("mouseleave", () => { if (doorHover || caseHover) { doorHover = false; caseHover = null; draw(false); } });
  canvas.addEventListener("click", (ev) => {
    const p = pos(ev);
    if (inDoor(p)) return openFree(freeMode);
    if (caseAt(p)) return openCase(caseAt(p));
    const i = floorAt(p);
    if (i !== null && floorState(i) !== "locked") openFloor(i + 1);
  });

  // oblaci sa strelicama
  function cloud(id, up) {
    const c = $(id), x = c.getContext("2d");
    const R = [[4, 20, 52, 16], [12, 10, 36, 10], [22, 2, 18, 8]];
    function paint(hover) {
      x.clearRect(0, 0, 64, 42);
      for (const [off, col] of [[3, DARK], [0, hover ? "#ffffff" : "#e7f0ff"]])
        for (const [rx, ry, rw, rh] of R) { x.fillStyle = col; x.fillRect(rx + off, ry + off, rw, rh); }
      const pts = up ? [[30, 12], [21, 26], [39, 26]] : [[30, 30], [21, 16], [39, 16]];
      x.fillStyle = "#3776ab"; x.beginPath(); x.moveTo(...pts[0]); x.lineTo(...pts[1]); x.lineTo(...pts[2]); x.fill();
    }
    paint(false);
    c.addEventListener("mouseenter", () => paint(true));
    c.addEventListener("mouseleave", () => paint(false));
    c.addEventListener("click", () => $("hotelScroll").scrollBy({ top: up ? -208 : 208, behavior: "smooth" }));
  }
  cloud("cloudUp", true); cloud("cloudDown", false);

  function toGround() { $("hotelScroll").scrollTop = $("hotelScroll").scrollHeight; }
  function start() { setup(); draw(); toGround(); }
  document.fonts.load('8px "Press Start 2P"').then(() => document.fonts.load('16px "Press Start 2P"')).then(() => {
    showTab("play"); start();
  });
  addEventListener("resize", () => { setup(); draw(); });
  return { draw, allDone, toGround };
})();

/* ---------------- nivoi, kviz ---------------- */
let cur = { floor: 1, level: 1 };

function getTask(f, l) {
  if (!CODE[f] || l < 1 || l > LEVELS) return null;
  if (!QUIZ[f]) { const c = CODE[f][l - 1]; return c && { type: "code", ...c }; }   // sprat bez kviza
  const i = Math.floor((l - 1) / 2);
  if (l % 2 === 1) return QUIZ[f][i] && { type: "quiz", ...QUIZ[f][i] };
  return CODE[f][i] && { type: "code", ...CODE[f][i] };
}

function openFloor(n) {
  cur.floor = n;
  showLevels();
}

function showLevels() {
  const n = cur.floor, done = progress.doneCount(n);
  $("levelsTitle").textContent = `Sprat ${n}: ${LESSONS[n - 1]}`;
  const grid = $("levelsGrid");
  grid.innerHTML = "";
  if (!CODE[n]) { grid.innerHTML = '<p class="note">Zadaci za ovaj sprat stizu uskoro.</p>'; }
  else for (let l = 1; l <= LEVELS; l++) {
    const st = progress.is(n, l) ? "done" : (l === done + 1 ? "cur" : "locked");
    const b = document.createElement("button");
    b.className = "lv " + st; b.textContent = l; b.disabled = st === "locked";
    b.addEventListener("click", () => openLevel(n, l));
    grid.appendChild(b);
  }
  showView("play", "v-levels");
}
$("levelsBack").onclick = goHotel;

function openLevel(f, l) {
  cur = { floor: f, level: l };
  const t = getTask(f, l);
  if (!t) return showLevels();
  const title = `Sprat ${f} - Nivo ${l}`;
  if (t.type === "quiz") loadQuiz(title, t); else loadTask(title, LESSONS[f - 1], t);
}

// Ukucan odgovor: visak razmaka i vrsta navodnika nisu bitni (isto kao norm_answer u play.py)
function normAnswer(s) {
  return s.replace(/"/g, "'").trim().replace(/\s+/g, " ").replace(/\s*([,()[\]{}])\s*/g, "$1");
}

// Tri vrste pitanja: jedan tacan (klik), vise tacnih (oznaci pa PROVERI), kucanje odgovora
function loadQuiz(title, t) {
  let done = false;
  const typed = t.options === null, multi = !typed && t.answer.length > 1;
  const box = $("quizOpts"), inp = $("quizInput"), check = $("quizCheck"), msg = $("quizMsg");
  $("quizTitle").textContent = title;
  $("quizQuestion").textContent = t.question;
  $("quizCode").innerHTML = highlight(t.code); $("quizCode").hidden = !t.code;
  msg.textContent = ""; $("quizNext").hidden = true;
  inp.hidden = !typed; inp.value = ""; inp.readOnly = false;
  check.hidden = !(typed || multi);
  box.innerHTML = "";

  const wrong = () => { msg.textContent = typed || multi ? "Još nije tačno. Probaj ponovo." : "Nije to. Probaj drugi odgovor."; };
  const finish = () => {
    done = true; msg.textContent = "Tačno"; check.hidden = true; $("quizNext").hidden = false;
    progress.mark(cur.floor, cur.level);
  };
  (t.options || []).forEach((o, k) => {
    const b = document.createElement("button");
    b.textContent = o;
    if (multi) b.setAttribute("aria-pressed", "false");
    b.onclick = () => {
      if (done) return;
      if (multi) b.setAttribute("aria-pressed", String(b.classList.toggle("sel")));
      else if (t.answer.includes(k)) { b.classList.add("ok"); finish(); }
      else { b.classList.add("bad"); b.disabled = true; wrong(); }
    };
    box.appendChild(b);
  });
  check.onclick = () => {
    if (done) return;
    const btns = [...box.children];
    const ok = typed ? normAnswer(inp.value) === normAnswer(t.answer)
      : btns.every((b, k) => b.classList.contains("sel") === t.answer.includes(k));
    if (!ok) return wrong();
    btns.forEach((b) => { if (b.classList.contains("sel")) b.classList.add("ok"); });
    inp.readOnly = true;
    finish();
  };
  inp.onkeydown = (e) => { if (e.key === "Enter") check.onclick(); };
  showView("play", "v-quiz");
}
$("quizBack").onclick = showLevels;
$("quizNext").onclick = next;

function next() {
  for (let l = cur.level + 1; l <= LEVELS; l++) if (getTask(cur.floor, l)) return openLevel(cur.floor, l);
  showLevels();
}

/* ---------------- Code Lab ---------------- */
// Poredjenje outputa: kao desktop verzija (razmaci na kraju reda se ignorisu),
// plus 20 i 20.0 su isto ako je LENIENT_NUMBERS ukljucen.
function norm(s) { return s.trim().split(/\r?\n/).map((l) => l.replace(/\s+$/, "")).join("\n"); }
function canonNums(s) {
  return s.replace(/(?<![\w.])-?\d+(?:\.\d+)?(?![\w.])/g, (m) => {
    const v = parseFloat(m);
    return Number.isSafeInteger(v) || !Number.isInteger(v) ? String(v) : m;
  });
}
function sameOutput(got, expected) {
  const a = norm(got), b = norm(expected);
  if (a === b) return true;
  return LENIENT_NUMBERS && canonNums(a) === canonNums(b);
}

// Boje za Python kod; ista pravila i boje su u highlight.py
const PY_KEYWORDS = new Set(("False None True and as assert async await break class continue def del elif else except " +
  "finally for from global if import in is lambda nonlocal not or pass raise return try while with yield").split(" "));
const PY_BUILTINS = new Set(("abs all any bool dict enumerate filter float format input int isinstance len list map max min " +
  "open print range reversed round set sorted str sum super tuple type zip").split(" "));
const PY_TOKEN = /(#[^\n]*)|([rbfu]{0,2}(?:"""[\s\S]*?(?:"""|$)|'''[\s\S]*?(?:'''|$)|"(?:\\.|[^"\\\n])*"?|'(?:\\.|[^'\\\n])*'?))|((?<![\p{L}\p{N}_])\d[\w.]*)|([\p{L}_][\p{L}\p{N}_]*)/giu;

// Svaka linija je poseban <div class="ln">, pa CSS dodaje brojeve i kad se linija prelomi
function highlight(src) {
  let html = "", pos = 0, prev = "";
  const add = (text, cls) => {
    html += text.split("\n").map((t) => (cls && t ? `<span class="${cls}">${esc(t)}</span>` : esc(t))).join("\n");
  };
  for (const m of src.matchAll(PY_TOKEN)) {
    add(src.slice(pos, m.index));
    pos = m.index + m[0].length;
    let cls = m[1] ? "com" : m[2] ? "str" : m[3] ? "num" : "";
    if (m[4]) {
      cls = PY_KEYWORDS.has(m[4]) ? "kw" : PY_BUILTINS.has(m[4]) || prev === "def" || prev === "class" ? "fn" : "";
      prev = m[4];
    }
    add(m[0], cls);
  }
  add(src.slice(pos));
  return html.split("\n").map((l) => `<div class="ln">${l || "<br>"}</div>`).join("");
}

// Editor koda (Code Lab i notebook): ispod providnog textarea stoji isti tekst u boji.
// Ctrl+Enter pokrece, Tab i Enter cuvaju uvlacenje. Vraca funkciju koja postavlja kod.
function codeEditor(code, onRun, cls) {
  const wrap = document.createElement("div"), pre = document.createElement("pre");
  wrap.className = "editor " + cls;
  pre.setAttribute("aria-hidden", "true");
  code.replaceWith(wrap);
  wrap.append(pre, code);
  const paint = () => { pre.innerHTML = highlight(code.value); };
  code.addEventListener("input", paint);
  code.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); onRun(); return; }
    if (e.key === "Tab") { e.preventDefault(); document.execCommand("insertText", false, "    "); return; }
    if (e.key === "Enter") {
      e.preventDefault();
      const pos = code.selectionStart, before = code.value.slice(0, pos);
      const line = before.slice(before.lastIndexOf("\n") + 1);
      let indent = line.match(/^\s*/)[0];
      if (line.trimEnd().endsWith(":")) indent += "    ";
      document.execCommand("insertText", false, "\n" + indent);
    }
  });
  paint();
  return (text) => { code.value = text; paint(); wrap.scrollTop = 0; };
}

// Ispis iz Pythona ide na stranicu u grupama. Posle svakog print-a posebno, 2000 redova bi
// zamrzlo stranicu na vise od 6 sekundi.
function outBuffer() {
  let el = null, text = "", timer = 0;
  const drop = () => { clearTimeout(timer); timer = 0; text = ""; };
  const flush = () => {
    const s = text;
    drop();
    if (s) { el.append(s); el.scrollTop = el.scrollHeight; }
  };
  return { drop, flush, add(target, s) { el = target; text += s; if (!timer) timer = setTimeout(flush, 30); } };
}

// Export: Chrome i Edge na racunaru pitaju gde da se sacuva; ostali browseri fajl preuzimaju
// u svoju fasciklu. Vraca poruku gde je fajl, ili null ako je igrac odustao.
async function saveFile(name, text, type) {
  if (window.showSaveFilePicker) {
    try {
      const h = await showSaveFilePicker({ id: "pyhotel", startIn: "documents", suggestedName: name,
        types: [{ accept: { [type]: [name.slice(name.lastIndexOf("."))] } }] });
      const w = await h.createWritable();
      await w.write(text);
      await w.close();
      return `Sačuvano na izabranom mestu: ${h.name}`;
    } catch (e) {
      if (e.name === "AbortError") return null;
    }
  }
  download(name, text, type);
  return `Preuzeto: ${name}. Nalazi se među preuzimanjima browsera (Downloads).`;
}
function download(name, text, type) {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([text], { type }));
  a.download = name;
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 10000);
}

/* ---------------- CSV fajlovi ---------------- */
// Zajednicki za Code Lab i notebook. Fajlovi su u IndexedDB dok ih korisnik (ili browser) ne ukloni.
// Baza vraca samo vezu ka fajlu (File), a sadrzaj Python procita tek na RUN (syncFiles u
// pyworker.js), pa sacuvani fajlovi ne usporavaju otvaranje stranice.
const csv = (() => {
  const MAX_MB = 20;
  const files = new Map(), input = $("csvInput");

  // jedna operacija nad bazom; bez baze (privatni mod) fajl traje do zatvaranja stranice
  const db = new Promise((ok, no) => {
    const r = indexedDB.open("pyhotel", 1);
    r.onupgradeneeded = () => r.result.createObjectStore("files");
    r.onsuccess = () => ok(r.result);
    r.onerror = () => no(r.error);
  });
  const query = (mode, fn) => db.then((d) => new Promise((ok, no) => {
    const t = d.transaction("files", mode), r = fn(t.objectStore("files"));
    t.oncomplete = () => ok(r.result);
    t.onerror = t.onabort = () => no(t.error);
  }));

  function render(msg = "", bad = false) {
    for (const id of ["labFiles", "nbFiles"]) {
      const row = $(id).lastElementChild;
      row.innerHTML = "";
      for (const name of files.keys()) {
        const chip = document.createElement("span"), x = document.createElement("button");
        chip.textContent = name; x.textContent = "×"; x.setAttribute("aria-label", "Ukloni " + name);
        x.onclick = () => { files.delete(name); query("readwrite", (s) => s.delete(name)).catch(() => {}); render(); };
        chip.appendChild(x); row.appendChild(chip);
      }
      if (msg) {
        const p = document.createElement("p");
        p.textContent = msg; p.classList.toggle("bad", bad); row.appendChild(p);
      }
    }
  }
  input.onchange = async () => {
    let bad = "", last = "", kept = true;
    const added = [];
    for (const f of input.files) {
      if (!/\.(csv|tsv|txt)$/i.test(f.name)) bad = `${f.name} nije CSV fajl.`;
      else if (f.size > MAX_MB * 1024 * 1024) bad = `${f.name} je veći od ${MAX_MB} MB.`;
      else { files.set(f.name, f); added.push(f); last = f.name; }
    }
    input.value = "";   // da isti fajl moze ponovo da se izabere
    const how = `Učitaj ga sa: pd.read_csv("${last}")`;
    render(bad || (last && how), !!bad);
    for (const f of added) await query("readwrite", (s) => s.put(f, f.name)).catch(() => (kept = false));
    if (!kept && !bad) render(how + ". Browser nije dozvolio čuvanje, pa fajl traje do zatvaranja stranice.");
  };
  for (const id of ["labFiles", "nbFiles"]) $(id).firstElementChild.onclick = () => input.click();
  query("readonly", (s) => s.getAll()).then((old) => {
    for (const f of old) if (!files.has(f.name)) files.set(f.name, f);
    render();
  }).catch(() => {});
  return { render, list: () => [...files.values()] };
})();

// Skriveni primeri za CHECK (checks.py): isto rade program i explain u checks.py
const CHECK_MARK = "@@CHECK@@[";
function checkProgram(code, tests) {
  const data = JSON.stringify([code, tests]), text = JSON.stringify(tests);
  // biblioteke za primere; Pyodide ih ucitava po ovim redovima
  const libs = [["numpy", "np."], ["pandas", "pd."]].filter(([, s]) => text.includes(s)).map(([l]) => `import ${l}\n`).join("");
  return `${libs}_check = {}\nexec(${JSON.stringify(window.HOTEL_DATA.checker)}, _check)\n_check['_all'](${JSON.stringify(data)})\n`;
}
function explainCheck(test, result) {
  if (result.missing && test.swap)
    return "Ispis je tačan, ali rezultat treba da izračunaš, a ne da ga prepišeš.\n" +
      `U kodu nema brojeva iz zadatka: ${result.missing.join(", ")}`;
  if (result.missing)
    return `Ispis je tačan, ali CHECK proba i druge podatke, a nema početnog reda za: ${result.missing.join(", ")}\n` +
      "Vrati taj red iz zadatka (npr. dugmetom BACK i ponovnim ulaskom), pa pritisni CHECK.";
  const what = test.opis ? "Provereno: " + test.opis : test.call ? "Provereno: " + test.call
    : test.swap ? "Provereno sa drugim brojevima u tvom kodu:\n" + test.swap.map(([a, b]) => `umesto ${a} stoji ${b}`).join("\n")
    : "Provereno sa:\n" + Object.entries(test.data).map(([k, v]) => `${k} = ${v}`).join("\n");
  return `Ispis za dati primer je tačan, ali za drugi primer nije.\n${what}\n\nTvoj rezultat:\n${result.out.trim() || "(nema ispisa)"}`;
}

const lab = (() => {
  let worker = null, running = false, checking = false, captured = "", expected = null, workerReady = false;
  let isFree = false, runId = 0, checked = "";   // checked: kod za koji je pokrenut CHECK
  let plot = null, drawing = false;   // plot: crtez posle tacnog resenja (LP zadaci), drawing: upravo se crta
  let tests = [], hidden = null;      // skriveni primeri i ispis njihove provere (null = ne radi se)
  const code = $("labCode"), out = $("labOut"), status = $("labStatus"), stdin = $("labStdinBox");
  const setCode = codeEditor(code, () => run(false), "numbered");

  function newWorker() {
    if (worker) worker.terminate();
    workerReady = false;
    worker = new Worker("pyworker.js");
    worker.onmessage = (e) => {
      const m = e.data;
      if (m.id !== undefined && m.id !== runId) return;   // ostatak koda sa prethodnog ekrana
      if (m.t === "out") write(m.s);
      else if (m.t === "status") status.textContent = hidden === null ? m.s : "Proveravam na drugim primerima...";
      else if (m.t === "ready") { workerReady = true; status.textContent = "Python je spreman."; }
      else if (m.t === "figs") m.figs.forEach((b64) => { const im = new Image(); im.src = "data:image/png;base64," + b64; $("labImgs").appendChild(im); });
      else if (m.t === "fatal") { write("Python nije mogao da se učita: " + m.s + "\n"); workerReady = false; setRunning(false); }
      else if (m.t === "done") finish();
    };
    worker.onerror = (e) => { write("[greška u radniku: " + (e.message || "nepoznata") + "]\n"); setRunning(false); };
  }
  const buffer = outBuffer();
  function write(s) {
    if (hidden !== null) { hidden += s; return; }   // proveru na skrivenim primerima igrac ne vidi
    buffer.add(out, s); if (checking) captured += s;
  }

  function setRunning(on) {
    running = on;
    $("labRun").disabled = on; $("labStop").disabled = !on; $("labCheck").disabled = on;
    if (!on) status.textContent = workerReady ? "Python je spreman." : "";
  }

  // Rezultat pise u traci ISPIS. true = tacno, false = netacno, pa se trazeni ispis
  // otvara ispod igracevog, null = jos nema provere
  function showResult(ok, want = expected) {
    $("labStatus").hidden = ok !== null;   // na telefonu nema mesta za oba
    $("labVerdict").textContent = ok === null ? "" : ok ? "Tačno" : "Netačno";
    $("labVerdict").className = ok ? "good" : "bad";
    $("labOutName").textContent = ok === false ? "TVOJ ISPIS" : "ISPIS";
    $("labWantBox").hidden = ok !== false;
    $("labWant").textContent = ok === false ? want : "";
  }
  // nov ispis vise ne odgovara trazenom; "Tacno" ostaje, zbog NEXT-a
  function clearWrong() { if (!$("labWantBox").hidden) showResult(null); }

  function run(isCheck) {
    if (running) return;
    clearWrong(); buffer.drop();
    if (!worker) newWorker();
    out.textContent = ""; $("labImgs").innerHTML = "";
    checking = isCheck; captured = ""; drawing = false; hidden = null;
    setRunning(true);
    status.textContent = "Pokrecem...";
    checked = code.value;
    worker.postMessage({ t: "run", id: ++runId, files: isFree ? csv.list() : [], code: code.value, stdin: stdin.value ? stdin.value.split("\n") : [] });
  }

  function finish() {
    buffer.flush();
    const wasChecking = checking;
    drawing = false;
    checking = false; setRunning(false);
    if (hidden !== null) { const text = hidden; hidden = null; return judge(text); }
    if (!wasChecking || expected === null) return;
    if (!sameOutput(captured, expected)) return showResult(false);
    if (!tests.length) return pass();
    hidden = "";
    setRunning(true);
    worker.postMessage({ t: "run", id: ++runId, code: checkProgram(checked, tests) });
  }

  // resen zadatak: NEXT, "Tacno" i crtez ako ga zadatak ima
  function pass() {
    $("labNext").hidden = false;
    showResult(true);
    progress.mark(cur.floor, cur.level);
    if (plot) { drawing = true; setRunning(true); worker.postMessage({ t: "run", id: ++runId, code: plot }); }
  }

  // rezultati skrivenih primera; prikazuje se prvi koji ne prolazi
  function judge(text) {
    const say = (s) => { buffer.add(out, "\n" + s + "\n"); buffer.flush(); };
    if (!text.includes(CHECK_MARK)) return say("[Provera je prekinuta.]");
    const results = JSON.parse("[" + text.split(CHECK_MARK)[1].split("\n")[0]);
    const i = tests.findIndex((t, k) => results[k].missing || !sameOutput(results[k].out, t.expected));
    if (i < 0) return pass();
    say(explainCheck(tests[i], results[i]));
    if (!results[i].missing) showResult(false, tests[i].expected);
  }

  function stop() { if (!running) return; hidden = null; newWorker(); buffer.flush(); setRunning(false); checking = false; out.textContent += "\n[zaustavljeno]"; }
  function reset() { hidden = null; clearWrong(); buffer.drop(); newWorker(); setRunning(false); checking = false; out.textContent = "Python restarted."; $("labImgs").innerHTML = ""; }

  function start(title, sub, taskText, starter, exp, free, plotCode = null, checks = []) {
    tests = checks; hidden = null;
    buffer.drop();
    if (running && !drawing) newWorker();   // kod sa prethodnog ekrana mozda nikad ne bi stao
    isFree = free; plot = plotCode; drawing = false; runId++;
    expected = exp; checking = false; showResult(null);
    $("labTitle").textContent = title; $("labSub").textContent = sub;
    $("labTask").textContent = taskText;
    setCode(starter); out.textContent = ""; $("labImgs").innerHTML = "";
    $("labCheck").hidden = free; $("labModes").hidden = $("labFiles").hidden = !free; csv.render(); $("labNext").hidden = true;
    stdin.value = ""; syncStdin();
    showView("play", "v-lab");
    if (!worker) newWorker();   // zagrej Python dok korisnik cita zadatak
    setRunning(false);
  }

  // slobodan Code Lab, bez provere; kod od ranije ostaje
  function openFree() {
    if (isFree) return showView("play", "v-lab");
    start("", "", "CODE LAB: piši Python i pritisni RUN (ili Ctrl+Enter).", store.get("pyhotel.lab", ""), null, true);
  }

  function syncStdin() { stdin.hidden = !/\binput\s*\(/.test(code.value); }

  $("labRun").onclick = () => run(false);
  $("labCheck").onclick = () => run(true);
  $("labStop").onclick = stop;
  $("labReset").onclick = reset;
  $("labNext").onclick = next;
  $("labBack").onclick = () => (isFree ? goHotel() : showLevels());
  code.addEventListener("input", () => { syncStdin(); if (isFree) store.set("pyhotel.lab", code.value); });
  $("labExport").onclick = async () => {
    if (!code.value.trim()) return csv.render("Nema koda za export.", true);
    const msg = await saveFile("code_lab.py", code.value, "text/x-python");
    if (msg) csv.render(msg);
  };
  return { start, openFree };
})();

function loadTask(title, sub, t) { lab.start(title, sub, t.text, t.starter, t.expected, false, t.plot, window.HOTEL_DATA.checks[`${cur.floor}-${cur.level}`]); }

// Slobodan rad bez zadatka: Code Lab ili notebook. Izbor se pamti dok je stranica otvorena.
let freeMode = "lab";
function openFree(mode) {
  freeMode = mode;
  if (mode === "lab") lab.openFree(); else notebook.open();
}
for (const id of ["labModes", "nbModes"]) {
  const [l, n] = $(id).children;
  l.onclick = () => { if (freeMode !== "lab") openFree("lab"); };
  n.onclick = () => { if (freeMode !== "notebook") openFree("notebook"); };
}

/* ---------------- Notebook ---------------- */
// Celije dele memoriju, kao u Jupyteru (isto kao cells.py). Ima svoj Worker, pa mu
// pokretanja u Code Labu ne brisu promenljive.
const notebook = (() => {
  const INTRO = "NOTEBOOK: ćelije dele memoriju, a promenljive ostaju do RESET-a.\nShift+Enter pokreće ćeliju i prelazi na sledeću.";
  const box = $("nbCells"), status = $("nbStatus");
  let worker = null, cells = [], queue = [], active = null, n = 0;   // active: celija koja se izvrsava

  const buffer = outBuffer();

  const note = (extra) => { $("nbTask").textContent = INTRO + (extra ? "\n" + extra : ""); };

  function newWorker() {
    if (worker) worker.terminate();
    worker = new Worker("pyworker.js");
    worker.onmessage = (e) => {
      const m = e.data;
      if (m.t === "status") status.textContent = m.s;
      else if (m.t === "ready") status.textContent = "Python je spreman.";
      else if (m.t === "fatal") {
        const s = "Python nije mogao da se učita: " + m.s;
        status.textContent = s;
        if (active) { buffer.flush(); active.out.append(s); active.count.textContent = "[ ]"; }
        active = null; dropQueue(); buttons();
      } else if (!active) return;
      else if (m.t === "out") buffer.add(active.out, m.s);
      else if (m.t === "figs") m.figs.forEach((b64) => { const im = new Image(); im.src = "data:image/png;base64," + b64; active.imgs.appendChild(im); });
      else if (m.t === "done") {
        buffer.flush();
        active.count.textContent = `[${++n}]`;
        active = null; status.textContent = "Python je spreman.";
        if (!m.ok) dropQueue();     // posle greske se preostale celije ne pokrecu
        nextInQueue();
      }
    };
  }
  function buttons() { $("nbStop").disabled = !active; }
  function dropQueue() { queue.forEach((c) => (c.count.textContent = "[ ]")); queue = []; }

  function enqueue(list) {
    for (const c of list) if (c !== active && !queue.includes(c)) { queue.push(c); c.count.textContent = "[*]"; }
    if (!active) nextInQueue();
  }
  function nextInQueue() {
    active = queue.shift() || null;
    buttons();
    if (!active) return;
    if (!worker) newWorker();
    active.out.textContent = ""; active.imgs.innerHTML = "";
    status.textContent = "Pokrecem...";
    worker.postMessage({ t: "run", keep: true, files: csv.list(), code: active.code.value, stdin: active.stdin.value ? active.stdin.value.split("\n") : [] });
  }

  const save = () => store.set("pyhotel.notebook", cells.map((c) => c.code.value));   // bez ispisa

  // .ipynb koji otvaraju Jupyter, Colab i VS Code (isto kao Notebook.export u cells.py)
  function toIpynb() {
    return JSON.stringify({
      cells: cells.filter((c) => c.code.value.trim()).map((c) => (
        { cell_type: "code", execution_count: null, metadata: {}, outputs: [], source: c.code.value })),
      metadata: { kernelspec: { display_name: "Python 3", language: "python", name: "python3" } },
      nbformat: 4, nbformat_minor: 4,
    }, null, 1);
  }

  function addCell(text = "") {
    const el = document.createElement("div");
    el.className = "cell";
    el.innerHTML = `<div class="cellbar"><span class="count">[ ]</span>
      <button class="ybtn ghost">UP</button><button class="ybtn ghost">DOWN</button><button class="ybtn ghost">DELETE</button><button class="ybtn">RUN</button></div>
      <textarea class="code" rows="2" aria-label="Kod" spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off"></textarea>
      <textarea class="stdin" rows="2" hidden spellcheck="false" placeholder="Ulaz za input(): svaka linija je jedan odgovor"></textarea>
      <pre class="out"></pre><div class="imgs"></div>`;
    const q = (s) => el.querySelector(s);
    const c = { el, count: q(".count"), code: q(".code"), stdin: q(".stdin"), out: q(".out"), imgs: q(".imgs") };
    const [up, down, del, run] = el.querySelectorAll("button");
    run.onclick = () => enqueue([c]);
    up.onclick = () => move(c, -1);
    down.onclick = () => move(c, 1);
    del.onclick = () => remove(c);
    c.code.addEventListener("input", () => {
      c.stdin.hidden = !/\binput\s*\(/.test(c.code.value);
      save();
    });
    c.code.addEventListener("keydown", (e) => {
      if (e.key !== "Enter" || !e.shiftKey) return;
      e.preventDefault(); e.stopImmediatePropagation();
      enqueue([c]);
      const nxt = cells[cells.indexOf(c) + 1] || addCell();
      nxt.code.focus(); nxt.el.scrollIntoView({ block: "nearest" });
    });
    codeEditor(c.code, () => enqueue([c]), "")(text);
    c.stdin.hidden = !/\binput\s*\(/.test(text);
    cells.push(c); box.appendChild(el);
    return c;
  }
  function move(c, d) {
    const i = cells.indexOf(c), j = i + d;
    if (j < 0 || j >= cells.length) return;
    cells.splice(i, 1); cells.splice(j, 0, c);
    box.insertBefore(c.el, cells[j + 1] ? cells[j + 1].el : null);
    save();
  }
  function remove(c) {
    if (c === active) return;     // prvo mora da stane
    queue = queue.filter((x) => x !== c);
    cells = cells.filter((x) => x !== c);
    c.el.remove();
    if (!cells.length) addCell();
    save();
  }

  // Pyodide ne moze da se prekine, pa i STOP pravi nov Python
  function restart(why) {
    buffer.drop();
    active = null; queue = []; n = 0;
    cells.forEach((c) => (c.count.textContent = "[ ]"));
    newWorker(); buttons(); note(why + ": pokreni ćelije ponovo.");
  }

  $("nbAdd").onclick = () => { const c = addCell(); c.code.focus(); c.el.scrollIntoView({ block: "nearest" }); };
  $("nbExport").onclick = async () => {
    if (!cells.some((c) => c.code.value.trim())) return csv.render("Nema koda za export.", true);
    const msg = await saveFile("notebook.ipynb", toIpynb(), "application/x-ipynb+json");
    if (msg) csv.render(msg);
  };
  $("nbAll").onclick = () => enqueue(cells);
  $("nbStop").onclick = () => { if (active) { buffer.flush(); active.out.append("\n[zaustavljeno]"); restart("Python je zaustavljen i promenljive su obrisane"); } };
  $("nbReset").onclick = () => restart("Python je restartovan");
  $("nbBack").onclick = goHotel;

  function open() {
    note();
    if (!cells.length) {
      const old = store.get("pyhotel.notebook", []);
      (Array.isArray(old) && old.length ? old : [""]).forEach((t) => addCell(String(t)));
    }
    showView("play", "v-notebook");
    if (!worker) newWorker();
    cells[0].code.focus();
  }
  return { open };
})();

/* ---------------- AI tutor (Gemini) ---------------- */
const SYSTEM =
  "You are Monty Python, the friendly tutor inside a Python learning game for university students. " +
  "Only answer questions about Python programming and the topics of the course (variables, strings, lists, " +
  "modules, conditions, loops, functions, files, classes, NumPy, Pandas, basic machine learning). If asked " +
  "about anything else, politely decline in one sentence and steer back to Python. Reply in the language the " +
  "student writes in (Serbian by default, Latin script). Keep answers short and beginner-friendly. Put code in " +
  "triple-backtick blocks. When a student is stuck on an exercise, prefer a hint or explanation first and show " +
  "the full solution only if they ask again.";
const WELCOME = "Hi! I'm Monty Python. Ask me anything about Python.";

// Markdown-lite: blok koda se otvara/zatvara samo linijom koja POCINJE sa ```,
// pa neparan broj ``` usred teksta ne pokvari ostatak poruke.
function fmt(text) {
  const out = []; let inCode = false, buf = [];
  const flushText = () => {
    if (!buf.length) return;
    out.push(esc(buf.join("\n")).replace(/\*\*(.+?)\*\*/g, "<b>$1</b>").replace(/`([^`\n]+)`/g, "<code>$1</code>").replace(/\n/g, "<br>"));
    buf = [];
  };
  const flushCode = () => { out.push(`<pre>${esc(buf.join("\n"))}</pre>`); buf = []; };
  for (const line of text.split("\n")) {
    if (/^\s*```/.test(line)) {
      if (inCode) { flushCode(); inCode = false; } else { flushText(); inCode = true; }
    } else buf.push(line);
  }
  inCode ? flushCode() : flushText();
  return out.join("");
}

const chat = (() => {
  const log = $("chatLog"), input = $("chatInput");
  let history = store.get("pyhotel.chat", []);     // [{role:"me"|"assistant", content}]
  let busy = false;
  // Kljuc je u sessionStorage (nestaje sa tabom), a u localStorage samo ako igrac to oznaci.
  // Ne u IndexedDB: do nje bi mogao da dodje i kod igraca iz pyworker.js.
  const TAB_KEY = "pyhotel.ai.key";
  let tabKey = "";
  try { tabKey = sessionStorage.getItem(TAB_KEY) || ""; } catch { /* privatni mod */ }
  const settings = () => {
    const s = { key: "", model: DEFAULT_MODEL, ...store.get("pyhotel.ai", {}) };
    return { key: tabKey || s.key, model: s.model, remembered: !!s.key };
  };
  function saveSettings(key, model, remember) {
    tabKey = remember ? "" : key;
    try { tabKey ? sessionStorage.setItem(TAB_KEY, tabKey) : sessionStorage.removeItem(TAB_KEY); } catch { /* ostaje u promenljivoj */ }
    store.set("pyhotel.ai", remember && key ? { key, model } : { model });
  }

  function bubble(role, html) {
    const d = document.createElement("div"); d.className = "msg " + role;
    d.innerHTML = `<div>${html}</div>`; log.appendChild(d); log.scrollTop = log.scrollHeight;
    return d.firstChild;
  }
  function render() {
    log.innerHTML = "";
    bubble("bot", esc(WELCOME));
    for (const m of history) bubble(m.role === "me" ? "me" : "bot", fmt(m.content));
    $("aiWho").textContent = "Monty Python · " + settings().model;
  }

  async function send(text) {
    const s = settings();
    if (!s.key) return bubble("err", "Nema API ključa. Pritisni ACCOUNT i nalepi ključ.");
    busy = true; $("chatSend").disabled = true;
    history.push({ role: "me", content: text });
    bubble("me", fmt(text));
    const target = bubble("bot", "...");
    let acc = "";
    try {
      const recent = history.slice(-30);
      while (recent.length && recent[0].role !== "me") recent.shift();   // razgovor mora da pocne porukom korisnika (kao u ai.py)
      const contents = recent.map((m) => ({ role: m.role === "me" ? "user" : "model", parts: [{ text: m.content }] }));
      const res = await fetch(
        `https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(s.model)}:streamGenerateContent?alt=sse`,
        { method: "POST", headers: { "Content-Type": "application/json", "x-goog-api-key": s.key },
          body: JSON.stringify({ systemInstruction: { parts: [{ text: SYSTEM }] }, contents }) });
      if (!res.ok) throw { status: res.status };
      const reader = res.body.getReader(), dec = new TextDecoder();
      let buf = "";
      for (;;) {
        const { done, value } = await reader.read();
        if (done) break;
        buf += dec.decode(value, { stream: true });
        let nl;
        while ((nl = buf.indexOf("\n")) >= 0) {
          const line = buf.slice(0, nl).trim(); buf = buf.slice(nl + 1);
          if (!line.startsWith("data:")) continue;
          try {
            const j = JSON.parse(line.slice(5));
            const parts = (j.candidates && j.candidates[0] && j.candidates[0].content && j.candidates[0].content.parts) || [];
            for (const p of parts) if (p.text) { acc += p.text; target.innerHTML = fmt(acc); log.scrollTop = log.scrollHeight; }
          } catch { /* nepotpun chunk */ }
        }
      }
      history.push({ role: "assistant", content: acc || "(prazan odgovor)" });
      if (!acc) target.textContent = "(prazan odgovor)";
    } catch (ex) {
      history.pop();   // izbaci pitanje koje nije dobilo odgovor
      const c = ex && ex.status;
      let msg = "Greška: " + ((ex && ex.message) || "mreža ili CORS").replaceAll(s.key, "***");   // kljuc ne sme na ekran
      if (c === 400 || c === 401 || c === 403) msg = "Ključ nije ispravan ili nema pristup (moguće je i da besplatan nivo nije dostupan u tvom regionu).";
      else if (c === 404) msg = `Model '${s.model}' ne postoji. Promeni ime modela u ACCOUNT.`;
      else if (c === 429) msg = "Dostigao si besplatni limit. Probaj kasnije.";
      target.parentElement.className = "msg err"; target.textContent = msg;
    }
    store.set("pyhotel.chat", history.slice(-60));
    busy = false; $("chatSend").disabled = false;
  }

  $("chatForm").addEventListener("submit", (e) => {
    e.preventDefault();
    const t = input.value.trim();
    if (!t || busy) return;
    input.value = ""; send(t);
  });
  $("aiClear").onclick = () => { if (busy) return; history = []; store.set("pyhotel.chat", []); render(); };
  // sacuvan kljuc se ne upisuje u polje, vidi se samo da postoji
  function showAccount(status) {
    const s = settings();
    $("accKey").value = ""; $("accKey").placeholder = s.key ? "Sačuvan. Nalepi nov da ga zameniš." : "";
    $("accRemember").checked = s.remembered; $("accDelete").hidden = !s.key;
    $("accModel").value = s.model; $("accStatus").textContent = status;
  }
  $("aiAccount").onclick = () => { showAccount(""); showView("ai", "v-account"); };
  $("accBack").onclick = () => { showView("ai", "v-chat"); render(); };
  $("accSave").onclick = () => {
    const key = $("accKey").value.trim() || settings().key;   // prazno polje ostavlja stari kljuc
    saveSettings(key, $("accModel").value.trim() || DEFAULT_MODEL, $("accRemember").checked);
    showAccount("Sačuvano.");
  };
  $("accDelete").onclick = () => { saveSettings("", settings().model, false); showAccount("Ključ je obrisan iz ovog browsera."); };
  render();
})();

showTab("play");

