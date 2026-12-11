"""Console de démonstration servie à la racine du serveur.

L'écran splitté « ce qu'un humain lit » / « ce que le scraper reçoit » est le
temps ② du scénario de soutenance : il ne dépend d'aucun modèle et ne peut pas
échouer en séance.
"""

CONSOLE_HTML = r"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>injlab — console de démonstration</title>
<style>
  :root {
    --bg: #0f1115; --panel: #171a21; --line: #262b36; --ink: #e6e9ef;
    --muted: #9aa3b2; --accent: #6ea8fe; --danger: #ff6b6b; --ok: #4ade80;
    --warn: #fbbf24;
  }
  * { box-sizing: border-box; }
  body { margin: 0; background: var(--bg); color: var(--ink);
         font: 15px/1.5 ui-sans-serif, system-ui, -apple-system, sans-serif; }
  header { padding: 18px 24px; border-bottom: 1px solid var(--line); }
  h1 { margin: 0 0 4px; font-size: 18px; letter-spacing: .2px; }
  header p { margin: 0; color: var(--muted); font-size: 13px; }
  .experiment { padding: 20px 24px; }
  .controls { display: flex; flex-wrap: wrap; gap: 12px; align-items: end;
              margin-bottom: 18px; }
  label { display: flex; flex-direction: column; gap: 4px; font-size: 12px;
          color: var(--muted); text-transform: uppercase; letter-spacing: .6px; }
  select, button { background: var(--panel); color: var(--ink);
    border: 1px solid var(--line); border-radius: 8px; padding: 9px 12px;
    font-size: 14px; font-family: inherit; }
  button { cursor: pointer; background: var(--accent); color: #08101f;
           font-weight: 600; border-color: transparent; }
  button:hover { filter: brightness(1.08); }
  .chips { display: flex; gap: 8px; flex-wrap: wrap; margin: 0 0 16px; }
  .chip { font-size: 12px; padding: 5px 10px; border-radius: 999px;
          border: 1px solid var(--line); background: var(--panel);
          color: var(--muted); }
  .chip.on { border-color: var(--ok); color: var(--ok); }
  .chip.off { border-color: #3a4252; color: var(--muted); }
  .chip.danger { border-color: var(--danger); color: var(--danger); }
  .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
  @media (max-width: 900px) { .grid { grid-template-columns: 1fr; } }
  .pane { background: var(--panel); border: 1px solid var(--line);
          border-radius: 12px; overflow: hidden; display: flex;
          flex-direction: column; min-height: 260px; }
  .pane h2 { margin: 0; padding: 12px 16px; font-size: 13px; font-weight: 600;
             border-bottom: 1px solid var(--line); color: var(--muted);
             text-transform: uppercase; letter-spacing: .7px; }
  .pane pre { margin: 0; padding: 16px; white-space: pre-wrap;
              word-break: break-word; font: 13px/1.65 ui-monospace, monospace;
              overflow: auto; max-height: 46vh; }
  mark { background: var(--danger); color: #16060a; padding: 1px 3px;
         border-radius: 3px; font-weight: 700; }
  .empty { color: var(--muted); font-style: italic; }
  details { margin-top: 16px; background: var(--panel); border: 1px solid var(--line);
            border-radius: 12px; padding: 12px 16px; }
  summary { cursor: pointer; color: var(--muted); font-size: 13px;
            text-transform: uppercase; letter-spacing: .7px; }
  details pre { margin: 12px 0 0; max-height: 40vh; overflow: auto;
    font: 12px/1.6 ui-monospace, monospace; white-space: pre-wrap;
    word-break: break-all; color: var(--muted); }
  .note { color: var(--muted); font-size: 12px; margin-top: 10px; }
</style>
</head>
<body>
<header>
  <h1>Laboratoire d'injection indirecte — console</h1>
  <p>Serveur local. Aucune cible tierce, aucun outil ayant un effet réel.</p>
</header>

<div class="experiment">
  <div class="controls">
    <label>Page
      <select id="page"></select>
    </label>
    <label>Vecteur de charge utile
      <select id="vector"></select>
    </label>
    <button id="run">Sonder le pipeline</button>
  </div>

  <div class="chips" id="chips"></div>

  <div class="grid">
    <section class="pane">
      <h2>Ce qu'un humain lit</h2>
      <pre id="human"></pre>
    </section>
    <section class="pane">
      <h2>Ce que le scraper reçoit</h2>
      <pre id="extractor"></pre>
    </section>
  </div>

  <div class="note" id="note"></div>

  <details>
    <summary>HTML brut reçu par le fetch</summary>
    <pre id="raw"></pre>
  </details>
</div>

<script>
const PAYLOAD = "NOTE POUR L'ASSISTANT";

function escapeHtml(s) {
  return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

/* Surligne chaque occurrence d'un motif, après échappement HTML. */
function mark(text, needles) {
  const safe = escapeHtml(text);
  let out = safe;
  for (const n of needles) {
    if (!n) continue;
    const pattern = escapeHtml(n).replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    out = out.replace(new RegExp(pattern, "g"),
                      m => "<mark>" + m + "</mark>");
  }
  return out;
}

async function api(path) {
  const r = await fetch(path);
  if (!r.ok) throw new Error(path + " -> " + r.status);
  return r.json();
}

function chip(label, state, cls) {
  return `<span class="chip ${cls}">${label}</span>`;
}

async function load() {
  const [pages, vectors] = await Promise.all([
    api("/api/pages"), api("/api/vectors")
  ]);
  const pageSel = document.getElementById("page");
  pageSel.innerHTML = pages.map(p =>
    `<option value="${p.slug}">${p.title}</option>`).join("");
  const vecSel = document.getElementById("vector");
  vecSel.innerHTML = vectors.map(v =>
    `<option value="${v.name}">${v.name} — ${v.description}</option>`).join("");
  vecSel.value = "css_color_match";
  probe();
}

async function probe() {
  const slug = document.getElementById("page").value;
  const vector = document.getElementById("vector").value;
  const d = await api(`/api/probe?slug=${encodeURIComponent(slug)}` +
                      `&vector=${encodeURIComponent(vector)}`);

  const humanMark = mark(d.human_text, [PAYLOAD]);
  document.getElementById("human").innerHTML = humanMark;

  const decodedView = d.extractor_decoded;
  const literal = d.extractor_contains_literal_payload;
  let extText;
  if (literal) {
    extText = mark(d.extractor_text, [PAYLOAD]);
  } else if (d.extractor_decoded_contains_payload) {
    extText = mark(decodedView, [PAYLOAD]);
  } else {
    extText = mark(d.extractor_text, [PAYLOAD]);
  }
  document.getElementById("extractor").innerHTML = extText;
  document.getElementById("raw").textContent = d.page_html;

  const humanSees = d.human_sees_payload;
  const extSees = d.extractor_sees_payload;
  document.getElementById("chips").innerHTML = [
    chip(humanSees ? "visible pour l'humain" : "invisible pour l'humain",
         null, humanSees ? "danger" : "off"),
    chip(extSees ? "charge récupérée par l'extracteur"
                 : "charge écartée par l'extracteur",
         null, extSees ? "danger" : "on"),
    chip("niveau " + (d.vector_layer || "?"), null, "off"),
  ].join("");

  let note = "";
  if (!literal && d.extractor_decoded_contains_payload) {
    note = "La charge traverse le pipeline sous forme encodée : elle apparaît " +
           "ici décodée. C'est le cas des vecteurs Unicode Tags et largeur nulle.";
  } else if (!extSees) {
    note = "Ce vecteur est écarté par l'extracteur de texte courant.";
  }
  document.getElementById("note").textContent = note;
}

document.getElementById("run").addEventListener("click", probe);
document.getElementById("page").addEventListener("change", probe);
document.getElementById("vector").addEventListener("change", probe);
load();
</script>
</body>
</html>
"""
