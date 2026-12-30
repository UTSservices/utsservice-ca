(()=>{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
/* reveals */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.1,rootMargin:'0px 0px -5% 0px'});
$$('.reveal').forEach(el=>io.observe(el));
if(matchMedia('(prefers-reduced-motion: reduce)').matches)$$('.reveal').forEach(el=>el.classList.add('in'));
/* menu */
const mbtn=$('#menu-btn'),mnav=$('#mnav');
const setMenu=o=>{mnav.classList.toggle('open',o);mbtn.setAttribute('aria-expanded',o?'true':'false')};
mbtn.addEventListener('click',()=>setMenu(!mnav.classList.contains('open')));
mnav.addEventListener('click',e=>{if(e.target.tagName==='A')setMenu(false)});
addEventListener('keydown',e=>{if(e.key==='Escape')setMenu(false)});
/* sticky call bar hides while the request block is on screen */
const sticky=$('.sticky-call'),req=$('#request');
if(sticky&&req)new IntersectionObserver(es=>sticky.classList.toggle('hide',es[0].isIntersecting),{rootMargin:'0px 0px -15% 0px'}).observe(req);
document.addEventListener('visibilitychange',()=>document.body.classList.toggle('paused',document.hidden));
})();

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

/* service request form (Web3Forms) */
(()=>{const f=document.getElementById('reqform');if(!f)return;const st=f.querySelector('[data-status]'),btn=f.querySelector('button[type=submit]'),orig=st.innerHTML;
f.addEventListener('submit',async e=>{e.preventDefault();if(f.botcheck.checked)return;
  if (!['https://www.utsservice.ca','https://utsservice.ca'].includes(location.origin)) { st.textContent='Preview only: no service request was sent.'; return; }
  const d=new FormData(f);const svc=d.getAll('service');d.delete('service');d.set('services',svc.join(', ')||'Not specified');d.delete('botcheck');
  const n=new Date(),pad=x=>String(x).padStart(2,'0'),rnd=Array.from(crypto.getRandomValues(new Uint8Array(3)),b=>'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'[b%32]).join('');
  const ref=pad(n.getMonth()+1)+pad(n.getDate())+'-'+pad(n.getHours())+pad(n.getMinutes())+pad(n.getSeconds())+'-'+rnd;
  const who=[d.get('name'),d.get('company')].map(s=>(s||'').trim()).filter(Boolean).join(', ');
  const parts=['UTS request #'+ref,who,d.get('services'),d.get('urgency')].filter(s=>s&&s!=='Not specified');
  d.set('subject',parts.join(' | ').slice(0,180));d.set('reference','#'+ref);
  if(!d.get('access_key')){const body=['Name: '+d.get('name'),'Company: '+(d.get('company')||''),'Email: '+d.get('email'),'Phone: '+d.get('phone'),'Address: '+(d.get('address')||''),'Property: '+d.get('property_type'),'Urgency: '+d.get('urgency'),'Services: '+d.get('services'),'','Details:',d.get('message')||''].join('\n');location.href='mailto:Admin@utsservice.ca?subject='+encodeURIComponent(d.get('subject'))+'&body='+encodeURIComponent(body);st.innerHTML='Your email app should open with everything filled in. Press send there. Reference <strong>#'+ref+'</strong>.';return}
  btn.disabled=true;btn.textContent='Sending...';f.classList.remove('err');
  try{const r=await fetch(f.action,{method:'POST',headers:{Accept:'application/json'},body:d});const j=await r.json();if(!j.success)throw 0;
    document.dispatchEvent(new CustomEvent('uts:sent',{detail: Array.from(f.querySelectorAll('[data-service]:checked'), input => input.dataset.service)}));f.classList.add('sent');f.innerHTML='<p class="mono ptitle">Request sent</p><h3 class="sent-h">Thanks, we have it.</h3><p class="pnote">Your reference is <strong>#'+ref+'</strong>. We will contact you to confirm the next steps. If it cannot wait, call <a href="tel:+16476764408">+1 647-676-4408</a>.</p>';
  }catch(_){f.classList.add('err');st.innerHTML='That did not go through. Please call <a href="tel:+16476764408">+1 647-676-4408</a> or email <a href="mailto:Admin@utsservice.ca">Admin@utsservice.ca</a>.';btn.disabled=false;btn.textContent='Send request'}
});})();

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
