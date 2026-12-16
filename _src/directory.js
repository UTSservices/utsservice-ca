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
