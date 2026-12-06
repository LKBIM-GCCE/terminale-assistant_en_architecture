/* Export PDF propre des fiches (projet Villa) : jsPDF + AutoTable, chargés à la demande.
   Chaque fiche : <div class="fiche" data-titre="…">, éléments repérés par data-pdf :
   field | choice | table | check | text. La synthèse : .synthese [data-tile]. */
(function () {
  var LIBS = [
    'https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js',
    'https://cdnjs.cloudflare.com/ajax/libs/jspdf-autotable/3.8.2/jspdf.plugin.autotable.min.js'
  ];
  var loading = null;
  function load() {
    if (loading) return loading;
    loading = LIBS.reduce(function (p, src) {
      return p.then(function () {
        return new Promise(function (ok, ko) {
          var s = document.createElement('script'); s.src = src; s.onload = ok;
          s.onerror = function () { ko(new Error('Chargement impossible : ' + src)); };
          document.head.appendChild(s);
        });
      });
    }, Promise.resolve());
    return loading;
  }

  // Caractères hors police standard du PDF
  var MAP = { '≥': '>=', '≤': '<=', '→': '->', '←': '<-', '✔': '', '✘': '', '☐': '[ ]', '☑': '[x]', '≈': '~', '−': '-', '‑': '-', ' ': ' ', ' ': ' ', '①': '(1)', '②': '(2)', '③': '(3)', '⚡': '', '·': '-' };
  function clean(t) {
    t = String(t == null ? '' : t).replace(/[≥≤→←✔✘☐☑≈−‑  ①②③⚡]/g, function (c) { return MAP[c]; });
    t = t.replace(/^\s+/, '');
    return t.replace(/[^\x00-\xFFŒœŠšŸŽž–—‘’“”•…€]/g, '');
  }
  function txt(el) { return el ? el.textContent.replace(/\s+/g, ' ').trim() : ''; }
  function get(k) { try { return localStorage.getItem('tebaa:' + k) || ''; } catch (e) { return ''; } }
  function hex(c) { c = c.replace('#', ''); return [parseInt(c.substr(0, 2), 16), parseInt(c.substr(2, 2), 16), parseInt(c.substr(4, 2), 16)]; }
  function slug(s) { return (s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^A-Za-z0-9-]+/g, '-').replace(/^-|-$/g, ''); }

  function cellValue(td) {
    var f = td.querySelector('input[type=text], textarea, select');
    if (f) return f.value;
    var r = td.querySelectorAll('input[type=radio], input[type=checkbox]');
    if (r.length) return Array.prototype.some.call(r, function (x) { return x.checked; }) ? 'X' : '';
    if (td.querySelector('button')) return null;
    return txt(td);
  }

  function info() {
    var b = document.body.dataset;
    return {
      projet: b.projet || 'Villa DUPONT', unite: b.unite || '', seance: b.seance || '', titre: b.titre || document.title,
      couleur: hex(b.couleur || '#2d5f8f'), enseignant: b.enseignant || '',
      nom: get('eleve-nom').toUpperCase(), prenom: get('eleve-prenom'),
      date: new Date().toLocaleDateString('fr-FR')
    };
  }

  function newDoc(I, sousTitre) {
    var doc = new window.jspdf.jsPDF({ unit: 'mm', format: 'a4' });
    doc.__I = I; doc.__y = 0; doc.__sous = sousTitre;
    return doc;
  }
  var M = 15, W = 210, H = 297;
  function bandeau(doc) {
    var I = doc.__I;
    doc.setFillColor.apply(doc, I.couleur); doc.rect(0, 0, W, 4, 'F');
    doc.setFont('helvetica', 'bold'); doc.setFontSize(8.5); doc.setTextColor(60);
    doc.text(clean(I.projet + ' - ' + I.unite + ' - ' + I.seance), M, 11);
    doc.setFont('helvetica', 'normal');
    doc.text(clean((I.nom || 'NOM') + ' ' + (I.prenom || 'Prénom') + ' - ' + I.date), W - M, 11, { align: 'right' });
    doc.setDrawColor(200); doc.line(M, 13.5, W - M, 13.5);
    doc.__y = 20;
  }
  function pieds(doc) {
    var n = doc.getNumberOfPages(), I = doc.__I;
    for (var i = 1; i <= n; i++) {
      doc.setPage(i); doc.setFont('helvetica', 'normal'); doc.setFontSize(8); doc.setTextColor(120);
      doc.line(M, H - 12, W - M, H - 12);
      doc.text(clean('Terminale Bac Pro TEB-AA - ' + doc.__sous), M, H - 7);
      doc.text(i + ' / ' + n, W - M, H - 7, { align: 'right' });
    }
  }
  function place(doc, h) { if (doc.__y + h > H - 18) { doc.addPage(); bandeau(doc); } }
  function para(doc, t, opts) {
    opts = opts || {};
    doc.setFont('helvetica', opts.bold ? 'bold' : (opts.italic ? 'italic' : 'normal'));
    doc.setFontSize(opts.size || 10); doc.setTextColor.apply(doc, opts.color || [30, 30, 30]);
    var lines = doc.splitTextToSize(clean(t), W - 2 * M - (opts.indent || 0));
    var lh = (opts.size || 10) * 0.42;
    lines.forEach(function (l) { place(doc, lh); doc.text(l, M + (opts.indent || 0), doc.__y); doc.__y += lh; });
    doc.__y += opts.after == null ? 1.5 : opts.after;
  }

  function entete(doc, I, titreDoc) {
    bandeau(doc);
    doc.setFont('helvetica', 'bold'); doc.setFontSize(9); doc.setTextColor.apply(doc, I.couleur);
    doc.text(clean(titreDoc.toUpperCase()), M, doc.__y); doc.__y += 7;
    para(doc, I.titre, { bold: true, size: 17, after: 3 });
    var pb = document.querySelector('.problematique');
    if (pb) para(doc, txt(pb), { italic: true, size: 10.5, color: [80, 80, 80], after: 3 });
    doc.autoTable({
      startY: doc.__y, margin: { left: M, right: M }, theme: 'grid',
      styles: { fontSize: 9, cellPadding: 1.8, textColor: 30, lineColor: 170 },
      columnStyles: { 0: { fontStyle: 'bold', cellWidth: 28, fillColor: [242, 244, 245] }, 2: { fontStyle: 'bold', cellWidth: 28, fillColor: [242, 244, 245] } },
      body: [[ 'Élève', clean((I.nom || '') + ' ' + (I.prenom || '')), 'Date', I.date ],
             [ 'Projet', clean(I.projet), 'Séance', clean(I.unite + ' - ' + I.seance) ],
             [ 'Classe', 'Terminale Bac Pro TEB-AA', 'Enseignant', clean(I.enseignant) ]].map(function (r) { return r.map(clean); })
    });
    doc.__y = doc.lastAutoTable.finalY + 8;
  }

  function travail() {
    var I = info();
    var doc = newDoc(I, 'Fiches de travail');
    entete(doc, I, 'Fiches de travail');
    document.querySelectorAll('.fiche').forEach(function (f) {
      place(doc, 18);
      doc.setFillColor.apply(doc, I.couleur); doc.rect(M, doc.__y - 4.5, 1.6, 6.5, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(12.5); doc.setTextColor(25);
      doc.text(clean(f.dataset.titre || ''), M + 4, doc.__y); doc.__y += 7;
      f.querySelectorAll('[data-pdf]').forEach(function (el) {
        var kind = el.dataset.pdf, label = el.dataset.label || '';
        if (kind === 'text') { para(doc, txt(el), { italic: true, size: 9, color: [90, 90, 90] }); }
        if (kind === 'field') {
          var inp = el.querySelector('input, textarea, select');
          var v = inp ? inp.value.trim() : '';
          place(doc, 10);
          para(doc, label, { bold: true, size: 9.5, after: 0.6 });
          if (v) v.split(/\n/).forEach(function (l) { para(doc, l || ' ', { size: 10, indent: 2, after: 0.3 }); });
          else para(doc, '(non renseigné)', { italic: true, size: 9, color: [150, 150, 150], indent: 2 });
          doc.__y += 2;
        }
        if (kind === 'choice') {
          var c = el.querySelector('input:checked');
          place(doc, 10);
          para(doc, label, { bold: true, size: 9.5, after: 0.6 });
          var lab = c ? (c.dataset.label || c.value) : '(non renseigné)';
          para(doc, lab, { size: 10, indent: 2, italic: !c, color: c ? [30, 30, 30] : [150, 150, 150] });
          doc.__y += 2;
        }
        if (kind === 'check') {
          if (label) para(doc, label, { bold: true, size: 9.5, after: 0.8 });
          el.querySelectorAll('input[type=checkbox]').forEach(function (cb) {
            para(doc, (cb.checked ? '[x] ' : '[  ] ') + txt(cb.closest('label')), { size: 9.5, indent: 2, after: 0.6 });
          });
          doc.__y += 2;
        }
        if (kind === 'table') {
          var t = el.tagName === 'TABLE' ? el : el.querySelector('table');
          var heads = Array.prototype.map.call(t.tHead.rows[0].cells, function (th) { return th.querySelector('.sr') ? null : clean(txt(th)); });
          var keep = heads.map(function (h) { return h !== null; });
          var body = [];
          Array.prototype.forEach.call(t.tBodies[0].rows, function (tr) {
            if (tr.classList.contains('exemple')) return;
            var row = [], j = 0;
            Array.prototype.forEach.call(tr.cells, function (td) {
              if (keep[j]) { var v = cellValue(td); row.push(clean(v == null ? '' : v)); }
              j += td.colSpan || 1;
            });
            if (row.some(function (x) { return x !== ''; }) || !t.classList.contains('editable')) body.push(row);
          });
          if (label) { place(doc, 12); para(doc, label, { bold: true, size: 9.5, after: 1 }); }
          doc.autoTable({
            startY: doc.__y, margin: { left: M, right: M, top: 20, bottom: 18 }, theme: 'grid',
            head: [heads.filter(function (h) { return h !== null; })], body: body.length ? body : [heads.filter(function (h) { return h !== null; }).map(function () { return ''; })],
            styles: { fontSize: 8.5, cellPadding: 1.6, textColor: 30, lineColor: 175, valign: 'top' },
            headStyles: { fillColor: I.couleur, textColor: 255, fontStyle: 'bold' },
            didDrawPage: function () { if (doc.internal.getCurrentPageInfo().pageNumber > 1) bandeau(doc); }
          });
          doc.__y = doc.lastAutoTable.finalY + 6;
        }
      });
      doc.__y += 4;
    });
    pieds(doc);
    doc.save(nom(I, 'Travail'));
  }

  function synthese() {
    var I = info();
    var doc = newDoc(I, 'Fiche synthèse');
    entete(doc, I, 'Fiche synthèse');
    var tiles = document.querySelectorAll('.synthese [data-tile]');
    var cw = (W - 2 * M - 6) / 2, ch = 46, x0 = M, y0 = doc.__y;
    Array.prototype.forEach.call(tiles, function (tl, i) {
      var col = i % 2, row = Math.floor(i / 2), x = x0 + col * (cw + 6), y = y0 + row * (ch + 6);
      if (y + ch > H - 20) return;
      doc.setDrawColor.apply(doc, I.couleur); doc.setLineWidth(0.6); doc.roundedRect(x, y, cw, ch, 3, 3, 'S');
      doc.setFillColor.apply(doc, I.couleur); doc.roundedRect(x, y, cw, 9, 3, 3, 'F'); doc.rect(x, y + 5, cw, 4, 'F');
      doc.setTextColor(255); doc.setFont('helvetica', 'bold'); doc.setFontSize(9.5);
      doc.text(clean(txt(tl.querySelector('.tile-titre'))).toUpperCase(), x + 4, y + 6.3);
      doc.setTextColor.apply(doc, I.couleur); doc.setFontSize(20);
      doc.text(clean(txt(tl.querySelector('.tile-gros'))), x + 4, y + 20);
      doc.setTextColor(40); doc.setFont('helvetica', 'normal'); doc.setFontSize(9.5);
      doc.text(doc.splitTextToSize(clean(txt(tl.querySelector('.tile-texte'))), cw - 8), x + 4, y + 28);
    });
    doc.__y = y0 + Math.ceil(tiles.length / 2) * (ch + 6) + 4;
    var acq = document.querySelectorAll('.acquis li');
    if (acq.length) {
      place(doc, 20);
      para(doc, 'Je sais… (cochez quand c\'est acquis)', { bold: true, size: 11.5, after: 2 });
      acq.forEach(function (li) {
        var cb = li.querySelector('input');
        para(doc, (cb && cb.checked ? '[x] ' : '[  ] ') + txt(li), { size: 10, indent: 2, after: 1 });
      });
    }
    pieds(doc);
    doc.save(nom(I, 'Synthese'));
  }

  function nom(I, quoi) {
    return ['VILLA', slug(I.unite), slug(I.seance), quoi, slug(I.nom) || 'NOM', slug(I.prenom) || 'Prenom'].join('_') + '.pdf';
  }

  document.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-pdf-action]'); if (!b) return;
    var a = b.getAttribute('data-pdf-action'), lab = b.textContent;
    b.disabled = true; b.textContent = 'Préparation du PDF…';
    load().then(function () { if (a === 'travail') travail(); else synthese(); })
      .catch(function (e) { alert(e.message); })
      .then(function () { b.disabled = false; b.textContent = lab; });
  });
})();
