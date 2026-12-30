// Keep preview events local. Only the production head initializes gtag.
(() => {
  const canonical = document.querySelector('link[rel=canonical]');
  if (!canonical) return;
  const page = new URL(canonical.href).pathname;
  const hosts = {
    'chatgpt.com':'chatgpt', 'chat.openai.com':'chatgpt', 'gemini.google.com':'gemini',
    'perplexity.ai':'perplexity', 'claude.ai':'claude', 'copilot.microsoft.com':'copilot',
    'google.ca':'google', 'google.com':'google', 'bing.com':'bing'
  };
  const host = document.referrer ? new URL(document.referrer).hostname : '';
  const domain = Object.keys(hosts).find(d => host === d || host.endsWith('.' + d));
  const source = !host ? 'unknown' : host === location.hostname ? 'internal' : hosts[domain] || 'other';
  const emit = (event, services = []) => {
    window.dataLayer = window.dataLayer || [];
    const params = {uts_page:page, uts_referrer:source};
    if (services.length) params.uts_service = services.length === 1 ? services[0] : services.includes('hardware-supply') && services.includes('hardware-installation') ? 'hardware-both' : 'multiple';
    window.dataLayer.push({event, ...params});
    const name = event === 'uts_view' ? 'page_view' :
                 event === 'uts_request_success' ? 'generate_lead' : event;
    if (typeof window.utsAnalyticsTrack === 'function') window.utsAnalyticsTrack(name, params);
  };
  emit('uts_view');
  document.addEventListener('click', e => {
    const a = e.target.closest('a');
    if (!a) return;
    if (a.protocol === 'tel:') emit('uts_call_click');
    else if (a.protocol === 'mailto:') emit('uts_email_click');
    else if (a.hash === '#request') emit('uts_request_click');
  });
  document.addEventListener('uts:sent', e => emit('uts_request_success', e.detail));
})();
