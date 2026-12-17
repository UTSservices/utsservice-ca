(() => {
  const menus = document.querySelectorAll('.service-menu');
  for (const menu of menus) {
    document.addEventListener('click', e => {
      if (!menu.contains(e.target)) menu.open = false;
    });
    document.addEventListener('focusin', e => {
      if (!menu.contains(e.target)) menu.open = false;
    });
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape' && menu.open) {
        menu.open = false;
        const button = menu.closest('.mnav') ? document.getElementById('menu-btn') : menu.querySelector('summary');
        button.focus();
      }
    });
  }

  const form = document.getElementById('reqform');
  if (!form) return;
  const requested = new URLSearchParams(location.search).get('service');
  const choice = [...form.querySelectorAll('[data-service]')].find(input => input.dataset.service === requested);
  if (choice) choice.checked = true;

  const supply = form.querySelector('[data-service="hardware-supply"]');
  const title = form.querySelector('.ptitle');
  const updateTitle = () => {
    title.textContent = supply.checked ? 'Request a hardware quote' : 'Request service';
  };
  supply.addEventListener('change', updateTitle);
  updateTitle();
})();

// Native disclosures keep the directory usable without scripts.
(() => {
  const library = document.querySelector('.library');
  if (!library) return;
  const controls = library.querySelector('.guide-controls');
  const search = controls.querySelector('input');
  const topic = controls.querySelector('select');
  const groups = library.querySelectorAll('details');
  const filter = () => {
    const words = search.value.toLowerCase().trim().split(/\s+/);
    const active = Boolean(words[0] || topic.value);
    let count = 0;
    for (const group of groups) {
      let matches = 0;
      for (const card of group.querySelectorAll('a')) {
        const text = Array.from(card.children, el => el.textContent).join(' ').toLowerCase() + ' ' + card.pathname.replace(/-/g, ' ');
        card.hidden = Boolean(topic.value && topic.value !== group.dataset.topic) ||
          !words.every(word => text.includes(word));
        if (!card.hidden) matches++;
      }
      group.hidden = !matches;
      group.open = active && matches > 0;
      count += matches;
    }
    library.querySelector('.picks').hidden = active;
    library.querySelector('[role=status]').textContent = count ?
      count + (count === 1 ? ' guide' : ' guides') : 'No matches. Try a shorter search or reset the filters.';
  };
  controls.hidden = false;
  controls.querySelector('button').onclick = () => {
    search.value = topic.value = '';
    filter();
    search.focus();
  };
  search.oninput = topic.onchange = filter;
  filter();
})();
