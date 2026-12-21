(()=>{
const PID='__FBPID__';if(!PID||PID.startsWith('__'))return;
const KEYS=['fiches-commande-v1','inventaire-v1','inventaire-edits-v1'];
const SK='sync-v1';let S={};try{S=JSON.parse(localStorage.getItem(SK)||'{}')||{}}catch(e){}
const saveS=()=>{try{localStorage.setItem(SK,JSON.stringify(S))}catch(e){}};
const rd=k=>{try{return JSON.parse(localStorage.getItem(k)||'{}')||{}}catch(e){return {}}};
const flatK=K=>{const F={};const o=rd(K);Object.keys(o).forEach(p=>{const v=o[p];if(v&&typeof v==='object'&&!Array.isArray(v))Object.keys(v).forEach(s=>{F[K+'~'+p+'~'+s]=JSON.stringify(v[s])});else F[K+'~'+p]=JSON.stringify(v)});return F};
const flat=()=>Object.assign({},...KEYS.map(flatK));
const unflatK=(F,K)=>{const o={};Object.keys(F).forEach(k=>{if(!k.startsWith(K+'~'))return;const [p,s]=k.slice(K.length+1).split('~');let v;try{v=JSON.parse(F[k])}catch(e){return}if(s===undefined)o[p]=v;else(o[p]=o[p]&&typeof o[p]==='object'?o[p]:{})[s]=v});return o};
const pick=(F,K)=>Object.keys(F).filter(k=>k.startsWith(K+'~')).sort().map(k=>k+'='+F[k]).join('\n');
const url=()=>`https://firestore.googleapis.com/v1/projects/${PID}/databases/(default)/documents/restos/${encodeURIComponent(S.code)}/s/data`;
const get=async()=>{const r=await fetch(url(),{cache:'no-store'});if(r.status===404)return null;if(!r.ok)throw new Error('get '+r.status);const j=await r.json();const f=((j.fields||{}).e||{}).mapValue||{};const F={};Object.entries(f.fields||{}).forEach(([k,v])=>{if(v&&'stringValue' in v)F[k]=v.stringValue});return F};
const patch=async(keys,F)=>{const q=keys.map(k=>'updateMask.fieldPaths='+encodeURIComponent('e.`'+k+'`')).join('&');const fields={};keys.forEach(k=>{if(k in F)fields[k]={stringValue:F[k]}});
const r=await fetch(url()+'?'+q,{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:{e:{mapValue:{fields}}}})});if(!r.ok)throw new Error('patch '+r.status)};
const busyInput=()=>{const a=document.activeElement;return a&&a.matches&&a.matches('input,select,textarea')&&!a.closest('#syncdlg')};
const writeLocal=(next,cur)=>{KEYS.forEach(K=>{if(pick(next,K)!==pick(cur,K)){try{localStorage.setItem(K,JSON.stringify(unflatK(next,K)))}catch(e){}const h=(window.__reload||{})[K];if(h)try{h()}catch(e){console.error(e)}}})};
let busy=false,state='';
const tick=async()=>{if(!S.code||busy)return;busy=true;
try{const cur=flat();
if(S.join){const r=await get();if(r){writeLocal(r,cur);S.snap=r}else S.snap={};delete S.join;saveS()}
const snap=S.snap||{};const c1=flat();
const dirty=[...new Set([...Object.keys(c1),...Object.keys(snap)])].filter(k=>c1[k]!==snap[k]);
for(let i=0;i<dirty.length;i+=60){const part=dirty.slice(i,i+60);await patch(part,c1);part.forEach(k=>{if(k in c1)snap[k]=c1[k];else delete snap[k]})}
S.snap=snap;saveS();
const r=await get()||{};
if(!busyInput()){const c2=flat();const next=Object.assign({},r);
[...new Set([...Object.keys(c1),...Object.keys(c2)])].forEach(k=>{if(c1[k]!==c2[k]){if(k in c2)next[k]=c2[k];else delete next[k]}});
S.snap=r;saveS();writeLocal(next,c2)}
S.last=Date.now();saveS();state='ok'}catch(e){console.warn(e);state='err'}finally{busy=false;ui()}};
let lastLocal='';const watch=()=>{if(!S.code)return;const c=JSON.stringify(flat());if(c!==lastLocal){const first=!lastLocal;lastLocal=c;if(!first)tick()}};
setInterval(watch,1500);setInterval(()=>{if(!document.hidden)tick()},10000);
document.addEventListener('visibilitychange',()=>{if(!document.hidden)tick()});addEventListener('online',tick);
// interface
const css=document.createElement('style');css.textContent=`#syncbtn{margin-top:22px;display:flex;align-items:center;gap:10px;font-size:15px;min-height:44px}
#syncbtn i{width:10px;height:10px;border-radius:50%;background:#B9AE9F;display:inline-block}#syncbtn.ok i{background:#2E8540}#syncbtn.err i{background:#C9821B}
#syncdlg{position:fixed;inset:0;z-index:40;background:rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center;padding:16px}#syncdlg[hidden]{display:none}
#syncdlg .box{background:var(--card);color:var(--ink);border-radius:16px;padding:22px;width:min(460px,100%);display:grid;gap:12px}
#syncdlg h3{margin:0;font-size:20px}#syncdlg p{margin:0;color:var(--mute);font-size:14px;line-height:1.45}
#syncdlg .code{font:600 20px ui-monospace,monospace;letter-spacing:.06em;background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:12px;text-align:center;user-select:all}
#syncdlg input{font:600 17px ui-monospace,monospace;text-transform:uppercase;min-height:46px;border:1px solid var(--line);border-radius:10px;padding:0 10px;background:var(--bg);color:var(--ink)}
#syncdlg .row{display:flex;gap:8px;flex-wrap:wrap;justify-content:flex-end}#syncdlg .main{background:var(--acc);color:var(--bg);border-color:var(--acc)}#syncdlg .err{color:#B3261E;font-size:14px}`;
document.head.appendChild(css);
const btn=document.createElement('button');btn.id='syncbtn';const menu=document.getElementById('menu');if(menu)menu.appendChild(btn);
const dlg=document.createElement('div');dlg.id='syncdlg';dlg.hidden=true;document.body.appendChild(dlg);
const hm=t=>new Date(t).toLocaleTimeString('fr-FR',{hour:'2-digit',minute:'2-digit'});
function ui(){btn.className=S.code?state:'';btn.innerHTML='<i></i>'+(!S.code?'Synchronisation entre appareils : désactivée':state==='err'?'Hors connexion, la synchro reprendra toute seule':S.last?'Synchronisé à '+hm(S.last):'Synchronisation…')}
const gen=()=>{const A='ABCDEFGHJKLMNPQRSTUVWXYZ23456789';const b=new Uint8Array(16);crypto.getRandomValues(b);const s=[...b].map(x=>A[x%A.length]).join('');return s.match(/.{4}/g).join('-')};
const norm=v=>v.toUpperCase().replace(/[^A-Z0-9]/g,'').match(/.{1,4}/g)?.join('-')||'';
function open(){dlg.hidden=false;
if(S.code){dlg.innerHTML=`<div class="box"><h3>Synchronisation active</h3><p>Pour relier un autre appareil (téléphone, tablette, ordinateur), ouvre l'appli dessus, touche « Synchronisation » puis « J'ai déjà un code », et saisis ce code :</p><div class="code">${S.code}</div><p>Garde ce code pour toi : il donne accès aux données du restaurant.</p><div class="row"><button data-a="off">Déconnecter cet appareil</button><button data-a="copy">Copier le code</button><button class="main" data-a="close">Fermer</button></div></div>`}
else{dlg.innerHTML=`<div class="box"><h3>Synchroniser les appareils</h3><p>Les commandes, l'inventaire et tes modifications de produits seront partagés entre tous les appareils reliés au même code.</p><p><b>Premier appareil :</b> crée un code.<br><b>Autres appareils :</b> saisis le code du premier. Leurs données locales seront remplacées par celles du serveur.</p><input data-f="code" placeholder="XXXX-XXXX-XXXX-XXXX" autocomplete="off" autocapitalize="characters" spellcheck="false"><div class="err"></div><div class="row"><button data-a="close">Annuler</button><button data-a="new">Créer un code</button><button class="main" data-a="join">J'ai déjà un code</button></div></div>`}}
dlg.addEventListener('click',async e=>{if(e.target===dlg){dlg.hidden=true;return}const b=e.target.closest('button');if(!b)return;const a=b.dataset.a;
if(a==='close')dlg.hidden=true;
if(a==='copy'){try{await navigator.clipboard.writeText(S.code);b.textContent='Copié'}catch(er){b.textContent='Sélectionne le code ci-dessus'}}
if(a==='off'){S={};saveS();state='';ui();open()}
if(a==='new'){S={code:gen(),snap:{}};saveS();state='';ui();open();tick()}
if(a==='join'){const v=norm(dlg.querySelector('[data-f=code]').value);if(v.replace(/-/g,'').length!==16){dlg.querySelector('.err').textContent='Le code fait 16 caractères, par exemple ABCD-EFGH-JKLM-NPQR.';return}
S={code:v,join:true};saveS();state='';ui();dlg.querySelector('.err').textContent='Connexion…';await tick();if(state==='err'){dlg.querySelector('.err').textContent='Connexion impossible. Vérifie internet et réessaie.';S={};saveS();ui();return}open()}});
btn.addEventListener('click',open);ui();tick();
})();
