/* Export PDF propre (projet Villa) : jsPDF + AutoTable, chargés à la demande.
   - Fiches de travail : .fiche [data-pdf=field|choice|table|check|text]
   - Fiche synthèse    : .syn-sheet [data-syn=h|p|ul|table|box]
   Mise en page inspirée des fiches méthode : cadre de page, en-tête avec code, pied de page. */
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
          s.onerror = function () { loading = null; ko(new Error('Chargement impossible : vérifiez la connexion internet.')); };
          document.head.appendChild(s);
        });
      });
    }, Promise.resolve());
    return loading;
  }

  // ---------- texte compatible avec la police standard du PDF
  var MAP = { '≥': '>=', '≤': '<=', '→': '->', '←': '<-', '✔': '', '✘': '', '☐': '[ ]', '☑': '[x]', '≈': '~', '−': '-', '‑': '-', ' ': ' ', ' ': ' ', '①': '(1)', '②': '(2)', '③': '(3)', '⚡': '', '✎': '' };
  function clean(t) {
    t = String(t == null ? '' : t).replace(/[≥≤→←✔✘☐☑≈−‑  ①②③⚡✎]/g, function (c) { return MAP[c]; });
    return t.replace(/[^\x00-\xFFŒœŠšŸŽž–—‘’“”•…€]/g, '');
  }
  function txt(el) { return el ? el.textContent.replace(/\s+/g, ' ').trim() : ''; }
  function get(k) { try { return localStorage.getItem('tebaa:' + k) || ''; } catch (e) { return ''; } }
  function hex(c) { c = c.replace('#', ''); return [0, 2, 4].map(function (i) { return parseInt(c.substr(i, 2), 16); }); }
  function mix(c, f) { return c.map(function (v) { return Math.round(v + (255 - v) * f); }); }
  function slug(s) { return (s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^A-Za-z0-9-]+/g, '-').replace(/^-|-$/g, ''); }

  // ---------- page
  var W = 210, H = 297, M = 16, TOP = 16, BOTTOM = H - 19, CW = W - 2 * M;
  function info() {
    var b = document.body.dataset, c = hex(b.couleur || '#2d5f8f');
    return { unite: b.unite || '', seance: b.seance || '', titre: b.titre || document.title, pole: b.poleNom || '', jour: b.jour || '',
             c: c, tint: mix(c, 0.88), tint2: mix(c, 0.95), enseignant: b.enseignant || '',
             nom: get('eleve-nom').toUpperCase(), prenom: get('eleve-prenom'), date: new Date().toLocaleDateString('fr-FR') };
  }
  function create(I, kind) {
    var doc = new window.jspdf.jsPDF({ unit: 'mm', format: 'a4' });
    doc.I = I; doc.kind = kind; doc.y = TOP;
    return doc;
  }
  function newPage(doc) { doc.addPage(); doc.y = TOP + 2; }
  var NOBREAK = false;
  function room(doc, h) { if (!NOBREAK && doc.y + h > BOTTOM) newPage(doc); }

  function header(doc) {
    var I = doc.I, x = M, y = 12, h = 25;
    doc.setFillColor.apply(doc, I.tint); doc.rect(x, y, CW, h, 'F');
    doc.setFillColor.apply(doc, I.c); doc.rect(x, y, 27, h, 'F');
    doc.setTextColor(255); doc.setFont('helvetica', 'bold'); doc.setFontSize(15);
    doc.text(clean(I.unite), x + 13.5, y + 11, { align: 'center' });
    doc.setFontSize(11); doc.text(clean(I.seance.replace('Séance ', 'S')), x + 13.5, y + 18, { align: 'center' });
    doc.setTextColor.apply(doc, I.c.map(function (v) { return Math.round(v * 0.75); }));
    doc.setFontSize(7.5); doc.text(doc.kind === 'synthese' ? 'FICHE SYNTHÈSE' : 'FICHES DE TRAVAIL', x + 31, y + 6);
    doc.setTextColor(25); doc.setFontSize(15);
    doc.text(doc.splitTextToSize(clean(I.titre), CW - 35)[0], x + 31, y + 13);
    doc.setFont('helvetica', 'normal'); doc.setFontSize(8.3); doc.setTextColor(70);
    doc.text(clean('Villa DUPONT   |   ' + I.unite + ' – ' + I.pole + '   |   ' + I.jour + '   |   ' + I.enseignant), x + 31, y + 18.8);
    doc.setFont('helvetica', 'bold'); doc.setTextColor(25);
    doc.text(clean('Élève : ' + (I.nom || '..................') + ' ' + (I.prenom || '..................') + '      Date : ' + I.date), x + 31, y + 23);
    doc.y = y + h + 9;
  }
  function frames(doc) {
    var n = doc.getNumberOfPages(), I = doc.I, lab = doc.kind === 'synthese' ? 'SYNTHÈSE' : 'TRAVAIL';
    for (var i = 1; i <= n; i++) {
      doc.setPage(i);
      doc.setDrawColor.apply(doc, I.c); doc.setLineWidth(0.5); doc.rect(7, 7, W - 14, H - 14, 'S');
      doc.setDrawColor(200); doc.setLineWidth(0.2); doc.line(M, H - 14, W - M, H - 14);
      doc.setFillColor.apply(doc, I.c); doc.rect(M, H - 11.6, 2.2, 2.2, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(7.5); doc.setTextColor.apply(doc, I.c);
      doc.text(lab, M + 3.5, H - 9.8);
      doc.setFont('helvetica', 'normal'); doc.setTextColor(110);
      doc.text(clean('Terminale Bac Pro TEB-AA – Projet Villa DUPONT – ' + I.unite + ' ' + I.seance), M + 21, H - 9.8);
      doc.text('Page ' + i + ' / ' + n, W - M, H - 9.8, { align: 'right' });
    }
  }

  // ---------- texte riche (gras)
  function runsOf(el) {
    var out = [];
    (function walk(n, b) {
      n.childNodes.forEach(function (c) {
        if (c.nodeType === 3) out.push({ t: c.textContent, b: b });
        else if (c.nodeType === 1) walk(c, b || c.tagName === 'B' || c.tagName === 'STRONG');
      });
    })(el, false);
    return out;
  }
  function wrapRuns(doc, runs, width, size) {
    var words = [];
    runs.forEach(function (r) {
      clean(r.t).replace(/\s+/g, ' ').split(/(\s)/).forEach(function (w) { if (w !== '') words.push({ t: w, b: r.b }); });
    });
    var lines = [[]], lw = 0;
    doc.setFontSize(size);
    words.forEach(function (w) {
      doc.setFont('helvetica', w.b ? 'bold' : 'normal');
      var ww = doc.getTextWidth(w.t);
      if (w.t === ' ' && lw === 0) return;
      if (lw + ww > width && w.t !== ' ') { lines.push([]); lw = 0; }
      if (w.t === ' ' && lw === 0) return;
      lines[lines.length - 1].push({ t: w.t, b: w.b, w: ww }); lw += ww;
    });
    return lines.filter(function (l) { return l.length; });
  }
  function drawLines(doc, lines, x, size, color, style) {
    var lh = size * 0.43;
    lines.forEach(function (l) {
      room(doc, lh);
      var cx = x;
      l.forEach(function (w) {
        doc.setFont('helvetica', style || (w.b ? 'bold' : 'normal')); doc.setFontSize(size); doc.setTextColor.apply(doc, color || [30, 30, 30]);
        doc.text(w.t, cx, doc.y); cx += w.w;
      });
      doc.y += lh;
    });
  }
  function H_(doc, t, size, indent) { return Math.max(1, wrapRuns(doc, [{ t: t, b: false }], CW - (indent || 0), size).length) * size * 0.43; }
  function plain(doc, t, o) {
    o = o || {};
    var size = o.size || 10, lines = wrapRuns(doc, [{ t: t, b: !!o.bold }], CW - (o.indent || 0), size);
    drawLines(doc, lines, M + (o.indent || 0), size, o.color, o.bold ? 'bold' : (o.italic ? 'italic' : null));
    doc.y += o.after == null ? 1.2 : o.after;
  }

  function box(doc, titre, runs) {
    var I = doc.I, size = 9.6, lines = wrapRuns(doc, runs, CW - 9, size), h = 8.5 + lines.length * size * 0.43;
    room(doc, h + 3);
    doc.setFillColor.apply(doc, I.tint); doc.rect(M, doc.y - 4.5, CW, h, 'F');
    doc.setFillColor.apply(doc, I.c); doc.rect(M, doc.y - 4.5, 1.4, h, 'F');
    doc.setFont('helvetica', 'bold'); doc.setFontSize(9.6); doc.setTextColor.apply(doc, I.c);
    doc.text(clean(titre), M + 4.5, doc.y); doc.y += 4.8;
    NOBREAK = true; drawLines(doc, lines, M + 4.5, size); NOBREAK = false;
    doc.y += 5;
  }
  function heading(doc, t) {
    room(doc, 24);
    doc.setFont('helvetica', 'bold'); doc.setFontSize(11.5); doc.setTextColor.apply(doc, doc.I.c);
    doc.text(clean(t), M, doc.y); doc.y += 5.5;
  }
  function estimate(doc, head, body, size) {
    var cw = CW / head.length, cpm = 1 / ((size || 8.8) * 0.19), h = 8;
    body.forEach(function (r) {
      var lines = Math.max.apply(null, r.map(function (c) { return Math.ceil((String(c).length + 1) / Math.max(4, (cw - 3.6) * cpm)) || 1; }));
      h += lines * (size || 8.8) * 0.42 + 3.6;
    });
    return h;
  }
  function table(doc, head, body, opts) {
    opts = opts || {};
    var est = estimate(doc, head, body, opts.size);
    if (est < BOTTOM - TOP - 10 && doc.y + est > BOTTOM) newPage(doc); else room(doc, 20);
    doc.autoTable({
      startY: doc.y - 2.5, margin: { left: M, right: M, top: TOP + 2, bottom: H - BOTTOM + 2 }, theme: 'grid', head: [head], body: body,
      rowPageBreak: 'avoid', showHead: 'everyPage',
      styles: { font: 'helvetica', fontSize: opts.size || 8.8, cellPadding: 1.8, textColor: 30, lineColor: [190, 196, 200], lineWidth: 0.2, valign: 'top' },
      headStyles: { fillColor: doc.I.c, textColor: 255, fontStyle: 'bold' },
      columnStyles: opts.firstBold ? { 0: { fontStyle: 'bold' } } : {},
      alternateRowStyles: opts.zebra ? { fillColor: doc.I.tint2 } : {}
    });
    doc.y = doc.lastAutoTable.finalY + 7;
  }
  function tableData(t) {
    var heads = Array.prototype.map.call(t.tHead.rows[0].cells, function (th) { return th.querySelector('.sr') ? null : clean(txt(th)); });
    var keep = heads.map(function (h) { return h !== null; }), body = [];
    Array.prototype.forEach.call(t.tBodies[0].rows, function (tr) {
      if (tr.classList.contains('exemple')) return;
      var row = [], j = 0;
      Array.prototype.forEach.call(tr.cells, function (td) {
        if (keep[j]) {
          var f = td.querySelector('input[type=text], textarea, select'), v;
          if (f) v = f.value; else if (td.querySelector('input[type=radio], input[type=checkbox]')) v = td.querySelector('input:checked') ? 'X' : ''; else v = txt(td);
          row.push(clean(v));
        }
        j += td.colSpan || 1;
      });
      if (!t.classList.contains('editable') || row.some(function (x) { return x !== ''; })) body.push(row);
    });
    heads = heads.filter(function (h) { return h !== null; });
    if (!body.length) body.push(heads.map(function () { return ' '; }), heads.map(function () { return ' '; }));
    return { head: heads, body: body };
  }
  function caseCochee(doc, x, on) {
    doc.setDrawColor(110); doc.setLineWidth(0.25); doc.rect(x, doc.y - 3, 3, 3, 'S');
    if (on) { doc.setFillColor.apply(doc, doc.I.c); doc.rect(x + 0.6, doc.y - 2.4, 1.8, 1.8, 'F'); }
  }

  // ---------- fiches de travail
  function travail() {
    var I = info(), doc = create(I, 'travail');
    header(doc);
    document.querySelectorAll('.fiche').forEach(function (f, idx) {
      if (idx > 0 && doc.y > BOTTOM - 75) newPage(doc);
      var first = f.querySelector('[data-pdf]'), need = 30;
      if (first && first.dataset.pdf === 'table') {
        var ft = first.tagName === 'TABLE' ? first : first.querySelector('table'), fd = tableData(ft);
        need = estimate(doc, fd.head, fd.body) + (first.dataset.label ? 6 : 0);
      }
      room(doc, 12 + Math.min(need, BOTTOM - TOP - 20));
      doc.setFillColor.apply(doc, I.c); doc.rect(M, doc.y - 5, CW, 7.5, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(11); doc.setTextColor(255);
      doc.text(clean(f.dataset.titre || ''), M + 3, doc.y); doc.y += 8.5;
      f.querySelectorAll('[data-pdf]').forEach(function (el) {
        var kind = el.dataset.pdf, label = clean(el.dataset.label || '');
        if (kind === 'text') { room(doc, H_(doc, txt(el), 9) + 2); plain(doc, txt(el), { italic: true, size: 9, color: [90, 90, 90] }); }
        if (kind === 'field') {
          var inp = el.querySelector('input, textarea, select'), v = inp ? inp.value.trim() : '';
          var hv = v ? v.split(/\n/).reduce(function (a, l) { return a + H_(doc, l || ' ', 10, 3); }, 0) : 10;
          room(doc, Math.min(H_(doc, label, 9.3) + hv + 4, 70));
          plain(doc, label, { bold: true, size: 9.3, after: 0.8 });
          if (v) {
            var p0 = doc.getNumberOfPages(), y0 = doc.y;
            v.split(/\n/).forEach(function (l) { plain(doc, l || ' ', { size: 10, indent: 3, after: 0.2 }); });
            if (doc.getNumberOfPages() === p0) { doc.setDrawColor.apply(doc, I.tint); doc.setLineWidth(0.9); doc.line(M + 0.8, y0 - 3.4, M + 0.8, doc.y - 3); }
          } else {
            doc.setDrawColor(185); doc.setLineWidth(0.2); doc.setLineDashPattern([0.6, 0.9], 0);
            doc.line(M + 3, doc.y + 1, W - M, doc.y + 1); doc.line(M + 3, doc.y + 6.5, W - M, doc.y + 6.5); doc.setLineDashPattern([], 0);
            doc.y += 9;
          }
          doc.y += 2.8;
        }
        if (kind === 'choice') {
          room(doc, H_(doc, label, 9.3) + 9);
          plain(doc, label, { bold: true, size: 9.3, after: 1.5 });
          var cx = M + 3;
          el.querySelectorAll('input[type=radio]').forEach(function (o) {
            var t = clean(o.dataset.label || o.value); doc.setFontSize(9.5); doc.setFont('helvetica', o.checked ? 'bold' : 'normal');
            var w = doc.getTextWidth(t) + 10;
            if (cx + w > W - M) { cx = M + 3; doc.y += 5.5; }
            caseCochee(doc, cx, o.checked);
            doc.setFont('helvetica', o.checked ? 'bold' : 'normal'); doc.setTextColor(30); doc.text(t, cx + 4.5, doc.y); cx += w;
          });
          doc.y += 7.5;
        }
        if (kind === 'check') {
          var cbs = el.querySelectorAll('input[type=checkbox]');
          room(doc, (label ? 6 : 0) + Math.min(cbs.length, 3) * 5.5);
          if (label) plain(doc, label, { bold: true, size: 9.3, after: 1.5 });
          cbs.forEach(function (cb) {
            var l = wrapRuns(doc, [{ t: txt(cb.closest('label')), b: false }], CW - 10, 9.5);
            room(doc, l.length * 4.1 + 1);
            caseCochee(doc, M + 3, cb.checked);
            drawLines(doc, l, M + 8.5, 9.5); doc.y += 1;
          });
          doc.y += 2.5;
        }
        if (kind === 'table') {
          var t = el.tagName === 'TABLE' ? el : el.querySelector('table'), d = tableData(t);
          var est = estimate(doc, d.head, d.body) + (label ? 6 : 0);
          if (est < BOTTOM - TOP - 10 && doc.y + est > BOTTOM) newPage(doc); else room(doc, (label ? 6 : 0) + 24);
          if (label) plain(doc, label, { bold: true, size: 9.3, after: 2.5 });
          table(doc, d.head, d.body, { firstBold: !t.classList.contains('editable') });
        }
      });
      doc.y += 4;
    });
    frames(doc);
    doc.save(nom(I, 'Travail'));
  }

  // ---------- fiche synthèse
  function synthese() {
    var I = info(), doc = create(I, 'synthese'), sec = document.querySelector('.synthese');
    header(doc);
    box(doc, 'Objectif de la séance', [{ t: sec.dataset.objectif || '', b: false }]);
    doc.y += 1;
    sec.querySelectorAll('.syn-sheet [data-syn]').forEach(function (el) {
      var k = el.dataset.syn;
      if (k === 'h') heading(doc, txt(el));
      if (k === 'p') { var l = wrapRuns(doc, runsOf(el), CW, 9.8); room(doc, l.length * 4.3); drawLines(doc, l, M, 9.8); doc.y += 3.5; }
      if (k === 'ul') {
        el.querySelectorAll('li').forEach(function (li) {
          var l = wrapRuns(doc, runsOf(li), CW - 6, 9.8); room(doc, l.length * 4.3);
          doc.setFillColor.apply(doc, I.c); doc.circle(M + 2, doc.y - 1.2, 0.7, 'F');
          drawLines(doc, l, M + 5, 9.8); doc.y += 0.9;
        });
        doc.y += 3;
      }
      if (k === 'table') { var d = tableData(el); table(doc, d.head, d.body, { firstBold: true, size: 9, zebra: true }); }
      if (k === 'box') { doc.y += 1; box(doc, el.dataset.titre || 'À retenir', runsOf(el.querySelector('p:last-child'))); doc.y += 1; }
    });
    var acq = document.querySelectorAll('.acquis li');
    if (acq.length) {
      room(doc, 14 + acq.length * 5.5);
      heading(doc, 'Je vérifie mes acquis');
      acq.forEach(function (li) {
        var cb = li.querySelector('input'), l = wrapRuns(doc, runsOf(li.querySelector('span') || li), CW - 10, 9.5);
        room(doc, l.length * 4.2);
        caseCochee(doc, M + 1, cb && cb.checked);
        drawLines(doc, l, M + 7, 9.5); doc.y += 1.3;
      });
    }
    frames(doc);
    doc.save(nom(I, 'Synthese'));
  }

  function nom(I, quoi) {
    return ['VILLA', slug(I.unite), slug(I.seance), quoi, slug(I.nom) || 'NOM', slug(I.prenom) || 'Prenom'].join('_') + '.pdf';
  }

  document.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-pdf-action]'); if (!b) return;
    var a = b.getAttribute('data-pdf-action'), lab = b.textContent;
    b.disabled = true; b.textContent = 'Préparation du PDF…';
    load().then(function () { if (a === 'travail') travail(); else synthese(); b.textContent = lab; })
      .catch(function (e) { b.textContent = e.message; setTimeout(function () { b.textContent = lab; }, 4000); if (window.console) console.error(e); })
      .then(function () { b.disabled = false; });
  });
})();
