# -*- coding: utf-8 -*-
"""Outil enseignant : comparer l'autoévaluation des élèves (PDF exportés) au contrôle de l'enseignant.
Page autonome prof/autoeval.html (non liée dans le menu). Les données restent dans le navigateur de l'enseignant."""
import json, html

def page(grilles, seances, niveaux):
    data = {str(n): {"titre": next((s["titre"] for s in seances if s["n"] == n), ""),
                     "ind": [{"c": c, "t": t} for c, t in lignes]} for n, lignes in grilles.items()}
    niv = [t for t, _ in niveaux]
    return '''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Outil enseignant · Autoévaluation vs contrôle</title>
<style>
:root{--n:#1F3864;--b:#0070C0;--c:#DEEAF6;--g:#27AE60;--o:#D35400;--r:#C0392B;--l:#d0d7de}
*{box-sizing:border-box}body{font:15px/1.45 system-ui,Segoe UI,Roboto,Arial,sans-serif;margin:0;color:#1d2733;background:#f6f8fa}
header{background:var(--n);color:#fff;padding:14px 22px}header h1{margin:0;font-size:20px}header p{margin:4px 0 0;opacity:.85;font-size:13px}
main{max-width:1280px;margin:0 auto;padding:18px}
.card{background:#fff;border:1px solid var(--l);border-radius:8px;padding:14px 16px;margin-bottom:16px}
h2{font-size:16px;margin:0 0 10px;color:var(--n)}
.drop{border:2px dashed var(--b);border-radius:8px;padding:22px;text-align:center;color:var(--b);background:#f3f8fd;cursor:pointer}
.drop.over{background:var(--c)}
textarea{width:100%;min-height:60px;font:12px monospace}
button,select{font:inherit}button{background:var(--b);color:#fff;border:0;border-radius:5px;padding:7px 12px;cursor:pointer}
button.ghost{background:#fff;color:var(--b);border:1px solid var(--b)}
table{border-collapse:collapse;width:100%;font-size:13px}th,td{border:1px solid var(--l);padding:5px 6px;text-align:center;vertical-align:middle}
th{background:#eef2f8}td.nom{text-align:left;white-space:nowrap;font-weight:600}
.cell{display:flex;gap:4px;align-items:center;justify-content:center}.auto{display:inline-block;min-width:20px;font-weight:700}
.sur{background:#FDEBD0}.sous{background:#E8F1FB}.egal{background:#E9F7EF}.faux{outline:2px solid var(--r);outline-offset:-2px}
.leg span{display:inline-block;padding:2px 8px;margin-right:8px;border-radius:4px;font-size:12px}
.grp{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px}.grp div{border:1px solid var(--l);border-radius:6px;padding:8px 10px}
.grp h3{margin:0 0 6px;font-size:14px}.muted{color:#5b6673;font-size:12.5px}.row{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
ul{margin:4px 0 0 18px;padding:0}
</style></head><body>
<header><h1>Autoévaluation des élèves · comparaison avec mon contrôle</h1>
<p>MDQB · grilles par compétences. Les données restent sur cet ordinateur (navigateur) : rien n'est envoyé en ligne.</p></header>
<main>
<div class="card"><h2>1 · Importer les autoévaluations</h2>
<div class="drop" id="drop">Glissez ici les PDF « AUTOEVAL_… » déposés par les élèves sur le Drive (ou cliquez pour les choisir)
<input type="file" id="file" accept="application/pdf" multiple hidden></div>
<p class="muted">Ou collez les codes de saisie (pied de page du PDF), un par ligne :</p>
<textarea id="codes" placeholder="TEBAA|MDQB|S5|DUPONT|Lea|2026-12-18|G:3,2,4,1,2|A:1,1,0,1,1,1"></textarea>
<div class="row"><button id="add">Ajouter les codes</button><span id="msg" class="muted"></span></div></div>

<div class="card"><div class="row"><h2 style="margin:0">2 · Séance</h2><select id="seance"></select>
<button class="ghost" id="csv">Exporter en CSV (Excel, Pronote)</button><button class="ghost" id="raz">Vider cette séance</button></div>
<p class="muted">Pour chaque élève et chaque indicateur : le chiffre en gras est son <b>autoévaluation</b> (1 à 4) ; choisissez à côté <b>votre niveau</b> de contrôle.</p>
<p class="leg"><span class="egal">Même niveau</span><span class="sur">Surestimation</span><span class="sous">Sous-estimation</span><span class="faux">Fausse certitude : se croit à 3-4, contrôlé à 1-2</span></p>
<div style="overflow:auto"><table id="tab"></table></div></div>

<div class="card"><h2>3 · Bilan par indicateur</h2><div style="overflow:auto"><table id="bilan"></table></div></div>
<div class="card"><h2>4 · Groupes de besoin (d'après votre contrôle)</h2><div id="groupes" class="grp"></div>
<p class="muted">Priorité de guidage : les élèves en <b>fausse certitude</b> pensent avoir compris. Reprenez avec eux l'indicateur concerné avant de passer à la suite (mémo, fiche méthode, exemple corrigé).</p></div>
</main>
<script>
var G = ''' + json.dumps(data, ensure_ascii=False) + ''';
var NIV = ''' + json.dumps(niv, ensure_ascii=False) + ''';
var KEY = 'tebaa-prof-autoeval';
var DB = {}; try { DB = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) {}
function save() { try { localStorage.setItem(KEY, JSON.stringify(DB)); } catch (e) {} }
function parse(code) {
  var p = code.trim().split('|'); if (p.length < 8 || p[0] !== 'TEBAA') return null;
  var g = p[6].replace('G:', '').split(',').map(Number), a = p[7].replace('A:', '').split(',').map(Number);
  return { projet: p[1], seance: p[2].replace('S', ''), nom: p[3], prenom: p[4], date: p[5], auto: g, acq: a };
}
function add(r) {
  if (!r) return 0; var s = r.seance; DB[s] = DB[s] || {}; var id = r.nom + ' ' + r.prenom;
  var old = DB[s][id] || {}; DB[s][id] = { nom: r.nom, prenom: r.prenom, date: r.date, auto: r.auto, acq: r.acq, prof: old.prof || [] };
  return 1;
}
function fromPdf(buf) {
  var s = new TextDecoder('latin1').decode(new Uint8Array(buf));
  var m = s.match(/TEBAA\\|[A-Z]+\\|S\\d+\\|[^|()]*\\|[^|()]*\\|[0-9-]+\\|G:[0-9,]*\\|A:[0-9,]*/);
  return m ? parse(m[0]) : null;
}
function files(list) {
  var n = 0, k = 0; Array.prototype.forEach.call(list, function (f) {
    f.arrayBuffer().then(function (b) { n += add(fromPdf(b)); k++; if (k === list.length) { save(); msg(n + ' autoévaluation(s) importée(s) sur ' + list.length + ' fichier(s).'); render(); } });
  });
}
function msg(t) { document.getElementById('msg').textContent = t; }
var drop = document.getElementById('drop'), file = document.getElementById('file');
drop.onclick = function () { file.click(); }; file.onchange = function () { files(file.files); };
drop.ondragover = function (e) { e.preventDefault(); drop.classList.add('over'); };
drop.ondragleave = function () { drop.classList.remove('over'); };
drop.ondrop = function (e) { e.preventDefault(); drop.classList.remove('over'); files(e.dataTransfer.files); };
document.getElementById('add').onclick = function () {
  var n = 0; document.getElementById('codes').value.split(/\\n+/).forEach(function (l) { n += add(parse(l)); });
  save(); msg(n + ' code(s) ajouté(s).'); render();
};
var sel = document.getElementById('seance');
Object.keys(G).forEach(function (k) { var o = document.createElement('option'); o.value = k; o.textContent = 'S' + k + ' · ' + G[k].titre; sel.appendChild(o); });
sel.onchange = render;
document.getElementById('raz').onclick = function () { if (confirm('Vider les données de cette séance ?')) { delete DB[sel.value]; save(); render(); } };
function cls(a, p) { if (!a || !p) return ''; var c = a === p ? 'egal' : (a > p ? 'sur' : 'sous'); if (a >= 3 && p <= 2) c += ' faux'; return c; }
function render() {
  var s = sel.value, g = G[s], el = DB[s] || {}, ids = Object.keys(el).sort();
  var h = '<tr><th>Élève</th>' + g.ind.map(function (x, i) { return '<th title="' + x.t.replace(/"/g, '&quot;') + '">' + x.c + '<br><span class="muted">I' + (i + 1) + '</span></th>'; }).join('') + '<th>Acquis cochés</th></tr>';
  ids.forEach(function (id) {
    var e = el[id]; h += '<tr><td class="nom">' + id + '<br><span class="muted">' + e.date + '</span></td>';
    g.ind.forEach(function (x, i) {
      var a = e.auto[i] || 0, p = e.prof[i] || 0;
      h += '<td class="' + cls(a, p) + '"><div class="cell"><span class="auto">' + (a || '–') + '</span><select data-id="' + id + '" data-i="' + i + '"><option value="0">?</option>' +
        [1, 2, 3, 4].map(function (v) { return '<option value="' + v + '"' + (p === v ? ' selected' : '') + '>' + v + '</option>'; }).join('') + '</select></div></td>';
    });
    var ok = e.acq.filter(Number).length; h += '<td>' + ok + ' / ' + e.acq.length + '</td></tr>';
  });
  if (!ids.length) h += '<tr><td colspan="' + (g.ind.length + 2) + '" class="muted">Aucune autoévaluation importée pour cette séance.</td></tr>';
  var tab = document.getElementById('tab'); tab.innerHTML = h;
  tab.querySelectorAll('select').forEach(function (x) { x.onchange = function () {
    var e = DB[s][x.dataset.id]; e.prof[+x.dataset.i] = +x.value; save(); render(); }; });
  // bilan
  var b = '<tr><th>Indicateur</th><th>Moy. auto</th><th>Moy. contrôle</th><th>Surestimations</th><th>Fausses certitudes</th></tr>';
  g.ind.forEach(function (x, i) {
    var A = [], P = [], sur = 0, faux = 0;
    ids.forEach(function (id) { var a = el[id].auto[i] || 0, p = el[id].prof[i] || 0; if (a) A.push(a); if (p) P.push(p);
      if (a && p && a > p) sur++; if (a >= 3 && p && p <= 2) faux++; });
    function m(v) { return v.length ? (v.reduce(function (s, x) { return s + x; }, 0) / v.length).toFixed(1) : '–'; }
    b += '<tr><td style="text-align:left"><b>I' + (i + 1) + ' · ' + x.c + '</b> ' + x.t + '</td><td>' + m(A) + '</td><td>' + m(P) + '</td><td>' + sur + '</td><td>' + (faux ? '<b style="color:#C0392B">' + faux + '</b>' : 0) + '</td></tr>';
  });
  document.getElementById('bilan').innerHTML = b;
  // groupes
  var gr = { r: [], c: [], a: [], f: [] };
  ids.forEach(function (id) {
    var P = el[id].prof.filter(Number); if (!P.length) return;
    var min = Math.min.apply(null, P), faibles = [], faux = [];
    g.ind.forEach(function (x, i) { var p = el[id].prof[i] || 0, a = el[id].auto[i] || 0; if (p && p <= 2) faibles.push('I' + (i + 1)); if (a >= 3 && p && p <= 2) faux.push('I' + (i + 1)); });
    var lib = id + (faibles.length ? ' (' + faibles.join(', ') + ')' : '');
    if (min <= 2) gr.r.push(lib); else if (min === 3) gr.c.push(id); else gr.a.push(id);
    if (faux.length) gr.f.push(id + ' (' + faux.join(', ') + ')');
  });
  function bloc(t, l, c, d) { return '<div style="border-left:4px solid ' + c + '"><h3>' + t + ' · ' + l.length + '</h3><p class="muted">' + d + '</p><ul>' + l.map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ul></div>'; }
  document.getElementById('groupes').innerHTML =
    bloc('Fausses certitudes', gr.f, '#C0392B', 'Se croient à 3-4, contrôlés à 1-2 : guidage prioritaire.') +
    bloc('À reprendre', gr.r, '#D35400', 'Au moins un indicateur à 1 ou 2 : remédiation ciblée.') +
    bloc('À consolider', gr.c, '#0070C0', 'Tous les indicateurs à 3 au moins : entraînement, moins de guidage.') +
    bloc('Autonomes', gr.a, '#27AE60', 'Tout à 4 : tutorat, approfondissement.');
}
document.getElementById('csv').onclick = function () {
  var s = sel.value, g = G[s], el = DB[s] || {};
  var rows = [['Seance', 'Nom', 'Prenom', 'Date'].concat(g.ind.map(function (x, i) { return 'I' + (i + 1) + ' auto'; }), g.ind.map(function (x, i) { return 'I' + (i + 1) + ' prof'; }), g.ind.map(function (x, i) { return 'I' + (i + 1) + ' ecart'; }))];
  Object.keys(el).sort().forEach(function (id) { var e = el[id];
    rows.push(['S' + s, e.nom, e.prenom, e.date].concat(g.ind.map(function (x, i) { return e.auto[i] || ''; }), g.ind.map(function (x, i) { return e.prof[i] || ''; }),
      g.ind.map(function (x, i) { return (e.auto[i] && e.prof[i]) ? e.auto[i] - e.prof[i] : ''; }))); });
  var csv = '\\ufeff' + rows.map(function (r) { return r.join(';'); }).join('\\n');
  var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([csv], { type: 'text/csv' })); a.download = 'autoeval_MDQB_S' + s + '.csv'; a.click();
};
render();
</script></body></html>'''
