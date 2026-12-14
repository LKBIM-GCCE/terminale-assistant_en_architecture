/* Export PDF de l'autoévaluation (grille par compétences + acquis), à déposer sur le Drive.
   Le PDF porte un code de saisie (visible en pied de page et dans les propriétés du fichier)
   que l'outil enseignant (prof/autoeval.html) relit pour comparer avec le contrôle de l'enseignant. */
(function () {
  var LIBS = ['https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js',
              'https://cdnjs.cloudflare.com/ajax/libs/jspdf-autotable/3.8.2/jspdf.plugin.autotable.min.js'];
  var loading = null;
  function load() {
    if (window.jspdf && window.jspdf.jsPDF && window.jspdf.jsPDF.API.autoTable) return Promise.resolve();
    if (loading) return loading;
    loading = LIBS.reduce(function (p, src) {
      return p.then(function () { return new Promise(function (ok, ko) {
        var s = document.createElement('script'); s.src = src; s.onload = ok;
        s.onerror = function () { loading = null; ko(new Error('Chargement impossible : vérifiez la connexion internet.')); };
        document.head.appendChild(s); }); });
    }, Promise.resolve());
    return loading;
  }
  function get(k) { try { return localStorage.getItem('tebaa:' + k) || ''; } catch (e) { return ''; } }
  function clean(t) { return String(t || '').replace(/[≥]/g, '>=').replace(/[≤]/g, '<=').replace(/[→]/g, '->').replace(/[^\x00-\xFFŒœ–—‘’“”•…]/g, ''); }
  function slug(s) { return (s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^A-Za-z0-9-]+/g, '-').replace(/^-|-$/g, ''); }
  function txt(el) { return el ? el.textContent.replace(/\s+/g, ' ').trim() : ''; }

  function exporter(sec) {
    var d = sec.dataset, nom = get('eleve-nom').trim(), prenom = get('eleve-prenom').trim();
    if (!nom || !prenom) { alert('Renseignez votre nom et votre prénom avant d\'exporter.'); return Promise.resolve(); }
    var NIV = ['Aucune maîtrise', 'Peu de maîtrise', 'Maîtrise partielle', 'Maîtrise totale'];
    var rows = [], niveaux = [];
    sec.querySelectorAll('tbody tr').forEach(function (tr, i) {
      var comp = tr.querySelector('th .mono') ? tr.querySelector('th .mono').textContent : '';
      var ind = txt(tr.querySelector('td'));
      var v = get(d.pid + '-gr-' + i); var n = v === '' ? 0 : (+v + 1);
      niveaux.push(n);
      rows.push([comp, clean(ind), n ? clean(NIV[n - 1]) : '—', '']);
    });
    var acq = [];
    document.querySelectorAll('.acquis input[type=checkbox][data-store]').forEach(function (c) {
      acq.push({ t: clean(txt(c.closest('label'))), ok: c.checked });
    });
    var date = new Date();
    var code = ['TEBAA', d.projet, 'S' + d.seance, slug(nom).toUpperCase(), slug(prenom), date.toISOString().slice(0, 10),
                'G:' + niveaux.join(','), 'A:' + acq.map(function (a) { return a.ok ? 1 : 0; }).join(',')].join('|');
    var doc = new window.jspdf.jsPDF({ unit: 'mm', format: 'a4' }), M = 15, W = 210;
    doc.setProperties({ title: 'Autoevaluation ' + d.projet + ' S' + d.seance, subject: code, author: slug(prenom) + ' ' + slug(nom).toUpperCase() });
    doc.setFillColor(31, 56, 100); doc.rect(M, 12, W - 2 * M, 20, 'F');
    doc.setTextColor(255); doc.setFont('helvetica', 'bold'); doc.setFontSize(14);
    doc.text(clean('AUTOÉVALUATION · ' + d.projet + ' · S' + d.seance), M + 4, 20);
    doc.setFontSize(10); doc.setFont('helvetica', 'normal'); doc.text(clean(d.titre), M + 4, 27);
    doc.setTextColor(30); doc.setFontSize(10.5);
    doc.text(clean('Élève : ' + nom.toUpperCase() + ' ' + prenom), M, 40);
    doc.text('Date : ' + date.toLocaleDateString('fr-FR'), W - M, 40, { align: 'right' });
    doc.autoTable({ startY: 45, margin: { left: M, right: M }, theme: 'grid',
      head: [['Comp.', 'Indicateur de réussite', 'Mon niveau', 'Niveau enseignant']], body: rows,
      styles: { fontSize: 9, cellPadding: 2, valign: 'middle' },
      headStyles: { fillColor: [0, 112, 192], textColor: 255 },
      columnStyles: { 0: { cellWidth: 16, fontStyle: 'bold' }, 2: { cellWidth: 32 }, 3: { cellWidth: 32 } } });
    var y = doc.lastAutoTable.finalY + 8;
    doc.setFont('helvetica', 'bold'); doc.setFontSize(11); doc.text(clean('À la fin de la séance, je suis capable de…'), M, y); y += 6;
    doc.setFont('helvetica', 'normal'); doc.setFontSize(9.5);
    acq.forEach(function (a) {
      var l = doc.splitTextToSize((a.ok ? '[x] ' : '[ ] ') + a.t, W - 2 * M);
      if (y + l.length * 4.5 > 270) { doc.addPage(); y = 20; }
      doc.text(l, M, y); y += l.length * 4.5 + 1;
    });
    y += 4; if (y > 250) { doc.addPage(); y = 20; }
    doc.setFont('helvetica', 'bold'); doc.text(clean('Ce que je n\'ai pas compris / mes questions :'), M, y);
    doc.setDrawColor(180); for (var k = 1; k <= 3; k++) doc.line(M, y + k * 7, W - M, y + k * 7);
    doc.setFont('courier', 'normal'); doc.setFontSize(7); doc.setTextColor(120);
    doc.text('Code de saisie : ' + code, M, 288);
    doc.save(['AUTOEVAL', d.projet, 'S' + d.seance, slug(nom).toUpperCase(), slug(prenom)].join('_') + '.pdf');
    return Promise.resolve();
  }

  document.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-autoeval-export]'); if (!b) return;
    var sec = b.closest('.grille-comp'), lab = b.textContent;
    b.disabled = true; b.textContent = 'Préparation du PDF…';
    load().then(function () { return exporter(sec); })
      .catch(function (e) { alert(e.message); })
      .then(function () { b.disabled = false; b.textContent = lab; });
  });
})();
