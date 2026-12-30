const test = require('node:test');
const assert = require('node:assert/strict');
const vm = require('node:vm');
const fs = require('node:fs');
const script = fs.readFileSync('_src/google-tag.html','utf8').replace(/^<script>\s*|\s*<\/script>\s*$/g,'');
const id = 'G-FBTDJ3ZKVH';
function harness({origin='https://www.utsservice.ca',saved=null}={}) {
  const appended=[], nodes={}, clicks={}, stored=new Map(saved===null?[]:[['uts-analytics-consent-v1',saved]]);
  for(const k of ['uts-privacy','uts-privacy-open','uts-privacy-allow','uts-privacy-deny','uts-privacy-close','uts-privacy-info','uts-privacy-details','uts-privacy-summary']) nodes[k]={hidden:true,addEventListener:(event,fn)=>{clicks[k]=fn},focus(){},setAttribute(){}};
  const location={origin,pathname:'/services/automatic-doors/',hostname:'www.utsservice.ca',protocol:'https:'};
  const document={readyState:'complete',referrer:'https://www.google.ca/search?q=private',head:{appendChild:n=>appended.push(n)},createElement:()=>({}),getElementById:k=>nodes[k],addEventListener(){}};
  const window={};
  vm.runInNewContext(script,{window,document,location,URL,Date,localStorage:{getItem:k=>stored.get(k)||null,setItem:(k,v)=>stored.set(k,v)}});
  const commands=()=>Array.from(window.dataLayer||[],x=>Array.from(x));
  const events=()=>commands().filter(x=>x[0]==='event').map(x=>x[1]);
  return {window,appended,nodes,clicks,stored,commands,events};
}
test('no Google request or analytics event before opt-in',()=>{
  const h=harness(); assert.equal(h.appended.length,0); assert.equal(h.nodes['uts-privacy'].hidden,false);
  h.window.utsAnalyticsTrack('page_view',{uts_page:'/services/automatic-doors/'});
  h.window.utsAnalyticsTrack('generate_lead',{uts_service:'automatic-doors'});
  assert.deepEqual(h.events(),[]);
  h.clicks['uts-privacy-info']();
  assert.equal(h.nodes['uts-privacy-details'].hidden,false);
  h.clicks['uts-privacy-close']();
  assert.equal(h.nodes['uts-privacy'].hidden,true);
  assert.equal(h.stored.size,0);
  assert.equal(h.appended.length,0);
  h.clicks['uts-privacy-open']();
  h.clicks['uts-privacy-deny']();
  assert.equal(h.stored.get('uts-analytics-consent-v1'),'deny');
  assert.equal(h.appended.length,0);
});
test('opt-in sends one current pageview and future leads only',()=>{
  const h=harness(); h.window.utsAnalyticsTrack('page_view',{uts_page:'/services/automatic-doors/'});
  h.window.utsAnalyticsTrack('generate_lead',{}); h.clicks['uts-privacy-allow']();
  assert.equal(h.appended.length,1); assert.match(h.appended[0].src,/G-FBTDJ3ZKVH$/);
  assert.deepEqual(h.events(),['page_view']);
  h.window.utsAnalyticsTrack('generate_lead',{uts_service:'automatic-doors'});
  assert.deepEqual(h.events(),['page_view','generate_lead']);
  assert.equal(h.stored.get('uts-analytics-consent-v1'),'allow');
  const early=h.commands().findIndex(x=>x[0]==='set'&&x[1].send_page_view===false);
  assert.ok(early>=0 && early<h.commands().findIndex(x=>x[0]==='js'));
  assert.equal(h.commands()[early][1].allow_google_signals,false);
  const granted=h.commands().find(x=>x[0]==='consent'&&x[1]==='update')[2];
  assert.equal(granted.analytics_storage,'granted'); assert.equal(granted.ad_storage,'denied');
  assert.equal(granted.ad_user_data,'denied'); assert.equal(granted.ad_personalization,'denied');
});
test('saved allow, duplicate prevention, and revocation',()=>{
  const h=harness({saved:'allow'}); assert.equal(h.appended.length,1);
  h.window.utsAnalyticsTrack('page_view',{}); h.window.utsAnalyticsTrack('page_view',{});
  assert.deepEqual(h.events(),['page_view']);
  h.clicks['uts-privacy-open'](); h.clicks['uts-privacy-deny']();
  h.window.utsAnalyticsTrack('generate_lead',{}); assert.deepEqual(h.events(),['page_view']);
  assert.equal(h.window['ga-disable-'+id],true); assert.equal(h.stored.get('uts-analytics-consent-v1'),'deny');
  h.clicks['uts-privacy-open'](); h.clicks['uts-privacy-allow'](); assert.equal(h.appended.length,1);
  assert.deepEqual(h.events(),['page_view']);
});
test('saved decline and localhost do not send data to Google',()=>{
  const d=harness({saved:'deny'}); d.window.utsAnalyticsTrack('page_view',{}); assert.equal(d.appended.length,0); assert.equal(d.nodes['uts-privacy'].hidden,true);
  const h=harness({origin:'http://127.0.0.1:4175'}); h.clicks['uts-privacy-allow'](); h.window.utsAnalyticsTrack('page_view',{}); assert.equal(h.appended.length,0); assert.deepEqual(h.events(),[]);
});
test('local form preview never transmits or opens email',async()=>{
 const src=fs.readFileSync('_src/form.js','utf8'); let submit;
 const status={innerHTML:''}, button={};
 const form={botcheck:{checked:false},querySelector:s=>s==='[data-status]'?status:button,addEventListener:(name,handler)=>{submit=handler}};
 const location={origin:'http://127.0.0.1:4175',href:'http://127.0.0.1:4175/'};
 vm.runInNewContext(src,{document:{getElementById:()=>form},location,fetch:()=>{throw Error('Transmission prohibited')},FormData:function(){throw Error('Should not read form input in preview')}});
 await submit({preventDefault(){}});
 assert.match(status.textContent,/Preview only/);
 assert.equal(location.href,'http://127.0.0.1:4175/');
});
test('event parameters exclude form PII and arbitrary event names',()=>{
 const h=harness({saved:'allow'});
 h.window.utsAnalyticsTrack('generate_lead',{uts_page:'/contact/',uts_service:'automatic-doors',uts_referrer:'google',name:'Synthetic person',email:'synthetic@example.invalid',phone:'5550100',message:'Synthetic private content'});
 h.window.utsAnalyticsTrack('unexpected_event',{email:'synthetic@example.invalid'});
 const ev=h.commands().filter(x=>x[0]==='event');
 assert.equal(ev.length,1);
 assert.deepEqual(JSON.parse(JSON.stringify(ev[0][2])),{uts_page:'/contact/',uts_referrer:'google',uts_service:'automatic-doors'});
});

test('the site does not queue raw events ahead of consent or tag configuration',()=>{
  const h=harness();
  const listeners={};
  const document={referrer:'',querySelector:()=>({href:'https://www.utsservice.ca/contact/'}),
    addEventListener:(key,fn)=>{listeners[key]=fn}};
  vm.runInNewContext(fs.readFileSync('_src/visibility.js','utf8'),{window:h.window,document,URL});
  listeners['uts:sent']({detail:['locksmith']});
  assert.equal(h.window.dataLayer,undefined);
  h.clicks['uts-privacy-allow']();
  assert.deepEqual(h.events(),['page_view']);
  listeners['uts:sent']({detail:['locksmith']});
  assert.deepEqual(h.events(),['page_view','generate_lead']);
  assert.ok(h.window.dataLayer.every(entry=>!entry.event));
});
