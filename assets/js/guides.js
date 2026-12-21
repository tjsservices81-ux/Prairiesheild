/* ============================================================
   PRAIRIE SHIELD — guides.js
   Learning Center: category filter + title/keyword search.
   Cards carry data-category and data-keywords; every card stays in
   the HTML, this only shows and hides them.
   ============================================================ */
(function () {
  'use strict';
  var tools = document.querySelector('[data-guide-tools]');
  var list = document.getElementById('guide-list');
  if (!tools || !list) { return; }

  var PAGE = 9;
  var input = document.getElementById('guide-search-input');
  var buttons = Array.prototype.slice.call(tools.querySelectorAll('[data-filter]'));
  var status = tools.querySelector('[data-guide-status]');
  var empty = document.querySelector('[data-guide-empty]');
  var more = document.querySelector('[data-guide-more]');
  var STOP = { a: 1, an: 1, the: 1, of: 1, 'in': 1, on: 1, to: 1, my: 1, is: 1, and: 1, or: 1, 'for': 1, vs: 1, i: 1, do: 1, does: 1 };
  var category = '';
  var limit = PAGE;

  function words(text) {
    return text.toLowerCase().replace(/[’']/g, '').split(/[^a-z0-9]+/).filter(Boolean);
  }
  // "cracks" finds "crack", "leaks" finds "leaking"
  function stem(w) { return w.length > 3 ? w.replace(/(ing|ed|es|s)$/, '') : w; }

  var guides = Array.prototype.map.call(list.children, function (card) {
    var title = card.querySelector('h3').textContent;
    var text = title + ' ' + card.querySelector('p').textContent + ' ' + card.getAttribute('data-keywords');
    return { el: card, category: card.getAttribute('data-category'), title: words(title), words: words(text) };
  });

  function matches(list, terms) {
    return terms.every(function (t) {
      return list.some(function (w) { return w.indexOf(t) === 0; });
    });
  }

  function render() {
    var typed = words(input.value);
    var terms = typed.filter(function (w) { return !STOP[w]; });
    terms = (terms.length ? terms : typed).map(stem);
    var found = guides.filter(function (g) { return matches(g.words, terms); });
    // Title matches first, then the rest; newest first within each.
    var inTitle = found.filter(function (g) { return matches(g.title, terms); });
    found = inTitle.concat(found.filter(function (g) { return inTitle.indexOf(g) < 0; }));
    var shown = found.filter(function (g) { return !category || g.category === category; });

    shown.concat(guides.filter(function (g) { return shown.indexOf(g) < 0; }))
      .forEach(function (g) { list.appendChild(g.el); });
    guides.forEach(function (g) {
      var at = shown.indexOf(g);
      g.el.hidden = at < 0 || at >= limit;
    });
    buttons.forEach(function (b) {
      var key = b.getAttribute('data-filter');
      b.setAttribute('aria-pressed', String(key === category));
      b.querySelector('[data-count]').textContent = found.filter(function (g) { return !key || g.category === key; }).length;
    });
    empty.hidden = shown.length > 0;
    more.hidden = shown.length <= limit;
    status.textContent = shown.length
      ? 'Showing ' + Math.min(limit, shown.length) + ' of ' + shown.length + (shown.length === 1 ? ' guide' : ' guides')
      : 'No guides found';
  }

  // Keep the view in the address bar so it can be shared and survives Back.
  function remember() {
    var url = new URL(window.location.href);
    var q = input.value.trim();
    if (q) { url.searchParams.set('q', q); } else { url.searchParams.delete('q'); }
    if (category) { url.searchParams.set('category', category); } else { url.searchParams.delete('category'); }
    window.history.replaceState(window.history.state, '', url);
  }
  function update() { limit = PAGE; render(); remember(); }

  buttons.forEach(function (b) {
    b.addEventListener('click', function () { category = b.getAttribute('data-filter'); update(); });
  });
  input.addEventListener('input', update);
  tools.querySelector('[data-guide-search]').addEventListener('submit', function (e) { e.preventDefault(); input.blur(); });
  document.querySelector('[data-guide-reset]').addEventListener('click', function () {
    category = ''; input.value = ''; update(); input.focus();
  });
  more.querySelector('button').addEventListener('click', function () {
    var before = limit;
    limit += PAGE;
    render();
    var visible = Array.prototype.filter.call(list.children, function (c) { return !c.hidden; });
    if (visible[before]) { visible[before].focus({ preventScroll: true }); }
  });

  var params = new URLSearchParams(window.location.search);
  var wanted = params.get('category') || '';
  if (buttons.some(function (b) { return b.getAttribute('data-filter') === wanted; })) { category = wanted; }
  input.value = params.get('q') || '';
  // A category whose first post is still scheduled has nothing to show yet.
  buttons.forEach(function (b) {
    var key = b.getAttribute('data-filter');
    if (key && !guides.some(function (g) { return g.category === key; })) { b.parentElement.hidden = true; }
  });
  render();
})();
