// Topic filter and view switch for the Papers page.
// The state lives in the URL hash, e.g. /papers/#nonlorentzian or /papers/#topics
(function () {
  const chips = document.querySelectorAll('#chips .chip');
  const viewButtons = document.querySelectorAll('.views button');
  const list = document.getElementById('view-list');
  const topics = document.getElementById('view-topics');
  const count = document.getElementById('count');

  function apply(tag, view) {
    chips.forEach(c => c.classList.toggle('on', c.dataset.tag === tag));
    viewButtons.forEach(b => b.classList.toggle('on', b.dataset.view === view));
    list.classList.toggle('hidden', view !== 'list');
    topics.classList.toggle('hidden', view !== 'topics');

    if (view === 'list') {
      let shown = 0;
      list.querySelectorAll('ul.entries').forEach(ul => {
        let any = false;
        ul.querySelectorAll('.entry').forEach(li => {
          const ok = !tag || li.dataset.tags.split(' ').includes(tag);
          li.classList.toggle('hidden', !ok);
          if (ok) { any = true; shown++; }
        });
        ul.classList.toggle('hidden', !any);
        ul.previousElementSibling.classList.toggle('hidden', !any); // year heading
      });
      count.textContent = tag ? shown + ' papers' : '';
    } else {
      topics.querySelectorAll('section').forEach(s => {
        s.classList.toggle('hidden', !!tag && s.dataset.topic !== tag);
      });
      count.textContent = '';
    }
  }

  function fromHash() {
    const h = decodeURIComponent(location.hash.slice(1));
    if (h === 'topics') return apply('', 'topics');
    if (h.startsWith('topics-')) return apply(h.slice(7), 'topics');
    apply(h, 'list');
  }

  function currentView() {
    return document.querySelector('.views button.on').dataset.view;
  }

  function go(tag, view) {
    const hash = view === 'topics' ? (tag ? 'topics-' + tag : 'topics') : tag;
    history.replaceState(null, '', hash ? '#' + hash : location.pathname);
    apply(tag, view);
  }

  chips.forEach(c => c.addEventListener('click', () => go(c.dataset.tag, currentView())));
  viewButtons.forEach(b => b.addEventListener('click', () => {
    const on = document.querySelector('#chips .chip.on');
    go(on ? on.dataset.tag : '', b.dataset.view);
  }));
  document.querySelectorAll('.entry .tag').forEach(t =>
    t.addEventListener('click', () => { go(t.dataset.tag, 'list'); window.scrollTo(0, 0); }));
  window.addEventListener('hashchange', fromHash);
  fromHash();
})();
