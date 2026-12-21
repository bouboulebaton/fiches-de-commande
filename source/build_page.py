import json, sys
sys.path.insert(0, sys.argv[1])
from data import CATS

data = json.dumps(CATS, ensure_ascii=False)

html = r'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Outil Antiquaires</title>
<meta name="claude:search" content="Fiches de commande d'un restaurant, rangées par catégorie et par fournisseur : crèmerie, poissons, fruits et légumes, viandes et charcuteries, choucroute, économat. On saisit la quantité de chaque produit, puis un récapitulatif par fournisseur se remplit et peut être copié. Tons neutres crème et brun, bandeaux de couleur par catégorie, comme un bon de commande.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#F4EFE6,#1B1916);--card:light-dark(#FFFDF9,#25221E);--ink:light-dark(#2B2622,#EDE6DC);--mute:light-dark(#7A7066,#A99F93);--line:light-dark(#E7DFD3,#3A352F);--acc:light-dark(#4A2F1C,#E2C9AE)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Inter,system-ui,sans-serif;overflow-x:clip}
main{max-width:1240px;margin:0 auto;padding:0 16px 48px}
button{font:inherit;min-height:44px;padding:0 16px;border-radius:10px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer}
button:focus-visible,input:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style></head><body>
<style>
header{padding:28px 0 12px;display:flex;flex-wrap:wrap;gap:12px 24px;align-items:end;justify-content:space-between}
h1{font-size:clamp(30px,5vw,44px);line-height:1.05;margin:0;font-weight:600;letter-spacing:-.02em}
.meta{display:flex;gap:10px;align-items:center;color:var(--mute);font-size:14px}
.meta input{font:inherit;font-size:16px;min-height:44px;border:1px solid var(--line);border-radius:10px;padding:0 10px;background:var(--card);color:var(--ink)}
nav{position:sticky;top:0;z-index:5;background:var(--bg);padding:10px 0;border-bottom:1px solid var(--line);display:flex;gap:8px;overflow-x:auto}
nav a{flex:none;text-decoration:none;color:var(--ink);font-size:14px;padding:10px 14px;border-radius:999px;background:var(--card);border:1px solid var(--line);white-space:nowrap}
nav a b{font-weight:500;color:var(--mute);margin-left:6px}
</style>
<main>
<style>
#menu{padding:28px 0}
#menu h1{font-size:clamp(30px,5vw,44px);line-height:1.05;margin:0 0 6px;font-weight:600;letter-spacing:-.02em}
#menu p{margin:0 0 26px;color:var(--mute)}
.big{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:18px}
.bt{display:flex;align-items:center;gap:18px;text-align:left;padding:26px 24px;min-height:140px;border-radius:22px;border:1px solid var(--line);background:var(--card);color:var(--ink);box-shadow:0 1px 2px rgba(60,40,20,.06),0 6px 20px rgba(60,40,20,.07);transition:transform .15s,box-shadow .15s}
.bt:hover{transform:translateY(-3px);box-shadow:0 3px 6px rgba(60,40,20,.08),0 14px 30px rgba(60,40,20,.12)}
.bt .ic{flex:none;width:76px;height:76px;border-radius:20px;display:grid;place-items:center;background:var(--tb);color:var(--tc)}
.bt .ic svg{width:40px;height:40px;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.bt b{display:block;font-size:24px;font-weight:600;margin-bottom:4px}
.bt small{font-size:14px;color:var(--mute)}
.tomenu{min-height:36px;padding:0 12px;font-size:14px;margin-top:20px}
</style>
<div id="menu"><h1>Outil Antiquaires</h1><p>Que veux-tu faire ?</p>
<div class="big">
<button class="bt" id="gocmd" style="--tb:#F6E9D3;--tc:#5C3A0A"><span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 3h6v3H9z"/><path d="M7 4.5H5.5A1.5 1.5 0 0 0 4 6v14a1.5 1.5 0 0 0 1.5 1.5h13A1.5 1.5 0 0 0 20 20V6a1.5 1.5 0 0 0-1.5-1.5H17"/><path d="M8 11h8M8 15h8M8 19h5"/></svg></span><span><b>Commandes</b><small>Fiches de commande par fournisseur ou par domaine</small></span></button>
<button class="bt" id="goinv" style="--tb:#E2EEFA;--tc:#0C447C"><span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 7l9-4 9 4v10l-9 4-9-4z"/><path d="M3 7l9 4 9-4M12 11v10"/><path d="M7.5 5l9 4"/></svg></span><span><b>Inventaire</b><small>Stock en chambre froide, congélateur et économat</small></span></button>
</div></div>
<div id="cmdwrap" hidden>
<button class="tomenu" data-menu>‹ Menu</button>
<header><h1>Fiches de commande</h1>
<div class="meta"><label for="date">Commande du</label><input type="date" id="date"></div></header>
<style>
#home h2{font-size:13px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--mute);margin:26px 0 12px}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,270px),1fr));gap:14px}
.tile{position:relative;display:flex;align-items:center;gap:14px;text-align:left;min-height:88px;padding:14px 16px;border-radius:18px;border:1px solid var(--line);background:var(--card);color:var(--ink);box-shadow:0 1px 2px rgba(60,40,20,.06),0 4px 14px rgba(60,40,20,.05);transition:transform .15s,box-shadow .15s,border-color .15s}
.tile:hover{transform:translateY(-2px);box-shadow:0 2px 4px rgba(60,40,20,.08),0 10px 24px rgba(60,40,20,.10);border-color:var(--tc)}
.tile:active{transform:translateY(0)}
.tile .ic{flex:none;width:56px;height:56px;border-radius:16px;display:grid;place-items:center;background:var(--tb);color:var(--tc);font-weight:700;font-size:19px;letter-spacing:.02em}
.tile[data-logo] .ic{width:84px;background:#fff;border:1px solid var(--line)}
.tile .ic{overflow:hidden}.tile .ic:has(img.fill){background:var(--lb);border-color:var(--lb)}.tile .ic img.fill{max-width:80px;max-height:52px}
.tile .ic img{max-width:74px;max-height:48px;object-fit:contain}
.tile .ic svg{width:30px;height:30px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.tile .tx{display:flex;flex-direction:column;gap:3px;min-width:0}
.tile .nm{font-size:17px;font-weight:600;line-height:1.2}
.tile .sb{font-size:13px;color:var(--mute);line-height:1.3}
.tile .ar{margin-left:auto;color:var(--mute);font-size:20px;transition:transform .15s}
.tile:hover .ar{transform:translateX(3px);color:var(--tc)}
.tile .bd{position:absolute;top:-8px;right:12px;background:var(--acc);color:var(--bg);font-size:12px;font-weight:600;padding:2px 9px;border-radius:999px}
#allbtn{margin-top:22px}
#allbtn{margin-top:18px}
#bar{display:flex;align-items:center;gap:12px;flex-wrap:wrap;padding:6px 0 4px}
#bar h2{margin:0;font-size:22px;font-weight:600}
[hidden]{display:none!important}
</style>
<div id="home"><h2>Commander par fournisseur</h2><div class="tiles" id="tsup"></div>
<h2>Par domaine</h2><div class="tiles" id="tcat"></div>
<button id="allbtn">Tout afficher</button></div>
<div id="bar" hidden><button id="back">← Accueil</button><h2 id="vt"></h2></div>
<nav id="nav"></nav>
<style>
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,360px),1fr));gap:16px;margin-top:20px;align-items:start}
section{scroll-margin-top:80px}
.cat{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden}
.cat h2{margin:0;font-size:20px;font-weight:600;padding:14px 16px 4px}
.sup{border-top:1px solid var(--line)}
.sh{display:flex;justify-content:space-between;align-items:baseline;padding:9px 16px;font-weight:600;font-size:15px}
.sh span{font-weight:400;font-size:13px;opacity:.8}
.sub{padding:12px 16px 4px;font-size:13px;color:var(--mute);font-weight:500}
.r{display:grid;grid-template-columns:minmax(0,1fr) 84px 116px;gap:10px;align-items:center;padding:5px 16px;border-top:1px solid var(--line);font-size:15px}
.r.on{background:light-dark(#FBF4E8,#2E2A24)}
.r input{width:92px;height:40px;font:inherit;font-size:16px;text-align:center;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink)}
.u{font-size:13px;color:var(--mute);text-align:left}
.r select{width:100%;height:40px;font:inherit;font-size:16px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);padding:0 4px}
.r input{width:84px}
.r.x input.xn{width:100%;text-align:left;padding:0 8px}
</style>
<style>
.grid.focus{grid-template-columns:1fr}
.grid.focus .items{columns:3 330px;column-gap:0;column-rule:1px solid var(--line)}
.items .r,.items .sub{break-inside:avoid}
.items .sub{break-after:avoid}
@media (min-width:900px){.grid.focus .r{padding:3px 14px;font-size:14.5px}.grid.focus .r input,.grid.focus .r select{height:34px}.grid.focus .sub{padding:8px 14px 2px}}
#fbar{position:fixed;left:0;right:0;bottom:0;z-index:6;background:var(--card);border-top:1px solid var(--line);box-shadow:0 -4px 16px rgba(0,0,0,.06)}
#fbar .in{max-width:1240px;margin:0 auto;padding:10px 16px;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
#fbar .n{flex:1;min-width:140px;font-size:14px;color:var(--mute)}
#fbar .n b{color:var(--ink)}
#fbar .main{background:var(--acc);color:var(--bg);border-color:var(--acc)}
body.hasbar main{padding-bottom:90px}
@media print{#home,#bar,nav,#fbar,#recap .acts,.sh span{display:none!important}
body{background:#fff}main{padding:0}header{padding:0 0 8px}
.grid,.grid.focus{display:block}.cat{border:0;margin-bottom:10px;break-inside:auto}
.r:not(.on),.sub,.sup:not(:has(.r.on)),.cat:not(:has(.r.on)){display:none!important}
.r.on{background:none;padding:2px 8px}.r input,.r select{border:0;background:none;appearance:none;-webkit-appearance:none;height:auto}
.grid.focus .items{columns:auto}#recap{display:none}}
</style>
<div class="grid" id="grid"></div>
<div id="fbar" hidden><div class="in"><span class="n" id="fn"></span><button id="fcopy">Copier</button><button class="main" id="fpdf">Exporter la feuille de commande</button></div></div>
<style>
#recap{margin-top:24px;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 16px}
#recap h2{margin:0 0 4px;font-size:22px;font-weight:600}
#recap p{margin:0 0 12px;color:var(--mute);font-size:14px}
.rs{columns:3 260px;column-gap:24px}
.rs div{break-inside:avoid;margin-bottom:14px}
.rs h3{margin:0 0 4px;font-size:15px;font-weight:600}
.rs li{font-size:14px}
.rs ul{margin:0;padding-left:18px}
.acts{display:flex;flex-wrap:wrap;gap:10px;margin-top:8px}
.acts .main{background:var(--acc);color:var(--bg);border-color:var(--acc)}
#ask{display:none;gap:10px;align-items:center;flex-wrap:wrap;font-size:14px}
#ask.show{display:flex}
#msg{font-size:14px;color:var(--mute);align-self:center}
</style>
<section id="recap"><h2>Récapitulatif par fournisseur</h2><p id="count">Aucune quantité saisie pour l'instant.</p>
<div class="rs" id="rs"></div>
<div class="acts"><button class="main" id="pdf">Exporter la feuille de commande</button><button id="copy">Copier la commande</button><button id="clear">Tout vider</button>
<span id="ask">Vider toutes les quantités ? <button id="yes">Oui, vider</button><button id="no">Annuler</button></span><span id="msg" aria-live="polite"></span></div>
</section>
</div>
__INVHTML__
</main>
<script>__JSPDF__</script>
<script>__INVJS__</script>
<script>
{
const CATS=__DATA__;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const KEY='fiches-commande-v1';
const UNITS=['Kg','Botte','Unités','Sac','Seau','Zip','Barquette'];
const MAP={kg:'Kg',botte:'Botte','pièce':'Unités',seau:'Seau',zip:'Zip',barquette:'Barquette'};
const defU=u=>MAP[u]||u||'';
const opts=u=>{const d=defU(u);const list=!d||UNITS.includes(d)?UNITS:[d,...UNITS];return (d?'':'<option value="">unité ?</option>')+list.map(x=>`<option>${esc(x)}</option>`).join('')};
let st={q:{},u:{},x:{},date:''};let view=null;
try{st=Object.assign(st,JSON.parse(localStorage.getItem(KEY)||'{}'))}catch(e){}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(st))}catch(e){}};
const pid=(c,s,p)=>(c.id+'__'+s.name+'__'+p).toLowerCase().normalize('NFD').replace(/[^a-z0-9]+/g,'-');
const count=c=>c.sups.reduce((a,s)=>a+s.groups.reduce((b,g)=>b+g[1].length,0),0);
const isDark=()=>{const t=document.documentElement.dataset.theme;return t?t==='dark':matchMedia('(prefers-color-scheme: dark)').matches};
document.getElementById('nav').innerHTML=CATS.map(c=>`<a href="#${c.id}">${esc(c.name)}<b>${count(c)}</b></a>`).join('');
const free=(c,s)=>[0,1].map(n=>`<div class="r x" data-x="${pid(c,s,'libre-'+n)}"><input class="xn" type="text" placeholder="Autre produit" aria-label="Produit libre"><input class="xq" type="number" inputmode="decimal" min="0" step="0.5" aria-label="Quantité produit libre"><select class="u xu" aria-label="Unité produit libre">${opts('')}</select></div>`).join('');
const grid=document.getElementById('grid');
grid.innerHTML=CATS.map(c=>`<section id="${c.id}" class="cat"><h2>${esc(c.name)}</h2>${c.sups.map(s=>`<div class="sup" data-s="${esc(s.name)}"><div class="sh" data-bg="${c.bg}" data-ink="${c.ink}" data-dbg="${c.dbg}" data-dink="${c.dink}">${esc(s.name)}<span>${s.groups.reduce((b,g)=>b+g[1].length,0)} produits</span></div><div class="items">${s.groups.map(g=>(g[0]?`<div class="sub">${esc(g[0])}</div>`:'')+g[1].map(([p,u])=>{const id=pid(c,s,p);return `<label class="r" for="${id}"><span>${esc(p)}</span><input id="${id}" type="number" inputmode="decimal" min="0" step="0.5" aria-label="Quantité ${esc(p)}"><select class="u" data-p="${id}" data-d="${esc(defU(u))}" aria-label="Unité ${esc(p)}">${opts(u)}</select></label>`}).join('')).join('')}${free(c,s)}</div></div>`).join('')}</section>`).join('');
const paint=()=>{const d=isDark();document.querySelectorAll('.sh').forEach(h=>{h.style.background=d?h.dataset.dbg:h.dataset.bg;h.style.color=d?h.dataset.dink:h.dataset.ink})};
paint();matchMedia('(prefers-color-scheme: dark)').addEventListener('change',paint);
new MutationObserver(paint).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});
const dateEl=document.getElementById('date');
const today=()=>{const n=new Date();return n.getFullYear()+'-'+String(n.getMonth()+1).padStart(2,'0')+'-'+String(n.getDate()).padStart(2,'0')};
const fmtDate=s=>{if(!s)return '';const [y,m,d]=s.split('-');return d+'/'+m+'/'+y};
const inView=(c,s)=>!view||(view.t==='sup'?s.name===view.v:view.t==='cat'?c.id===view.v:true);
const lines=()=>{const out=[];CATS.forEach(c=>c.sups.forEach(s=>{if(!inView(c,s))return;const it=[];s.groups.forEach(g=>g[1].forEach(([p,u])=>{const k=pid(c,s,p);const v=st.q[k];if(v&&+v>0)it.push([p,v,st.u[k]??defU(u)])}));[0,1].forEach(n=>{const o=st.x[pid(c,s,'libre-'+n)];if(o&&o.n&&o.q&&+o.q>0)it.push([o.n,o.q,o.u||''])});if(it.length)out.push({t:s.name+' · '+c.name,it})}));return out};
const recap=()=>{const L=lines();const n=L.reduce((a,x)=>a+x.it.length,0);const fn=document.getElementById('fn');if(fn)fn.innerHTML=n?`<b>${n}</b> produit${n>1?'s':''} à commander`:'Aucune quantité saisie';
document.getElementById('count').textContent=n?n+' produit'+(n>1?'s':'')+' à commander, '+L.length+' fiche'+(L.length>1?'s':'')+' fournisseur.':"Aucune quantité saisie pour l'instant.";
document.getElementById('rs').innerHTML=L.map(x=>`<div><h3>${esc(x.t)}</h3><ul>${x.it.map(([p,v,u])=>`<li>${esc(p)} : ${esc(v)}${u?' '+esc(u):''}</li>`).join('')}</ul></div>`).join('')};
const apply=()=>{dateEl.value=st.date||today();document.querySelectorAll('.r.x').forEach(r=>{const o=st.x[r.dataset.x]||{};r.querySelector('.xn').value=o.n||'';r.querySelector('.xq').value=o.q||'';r.querySelector('.xu').value=o.u||'';r.classList.toggle('on',!!(o.n&&o.q&&+o.q>0))});document.querySelectorAll('.r:not(.x) input').forEach(i=>{const v=st.q[i.id];i.value=v??'';i.closest('.r').classList.toggle('on',!!(v&&+v>0))});document.querySelectorAll('.r:not(.x) select').forEach(s=>{s.value=st.u[s.dataset.p]??s.dataset.d});recap()};
const snap=()=>window.claude?.hot?.snapshot?.(()=>st);
const setX=r=>{const o={n:r.querySelector('.xn').value.trim(),q:r.querySelector('.xq').value,u:r.querySelector('.xu').value};if(!o.n&&!o.q&&!o.u)delete st.x[r.dataset.x];else st.x[r.dataset.x]=o;r.classList.toggle('on',!!(o.n&&o.q&&+o.q>0));save();recap();snap()};
grid.addEventListener('input',e=>{const r=e.target.closest('.r.x');if(r)setX(r)});
grid.addEventListener('change',e=>{const s=e.target;if(s.closest('.r.x')){setX(s.closest('.r.x'));return}if(!s.matches('select'))return;if(s.value===s.dataset.d)delete st.u[s.dataset.p];else st.u[s.dataset.p]=s.value;save();recap();snap()});
grid.addEventListener('input',e=>{const i=e.target;if(!i.matches('input')||i.closest('.r.x'))return;if(i.value==='')delete st.q[i.id];else st.q[i.id]=i.value;i.closest('.r').classList.toggle('on',+i.value>0);save();recap();snap()});
dateEl.addEventListener('input',()=>{st.date=dateEl.value;save();snap()});
const msg=t=>{const m=document.getElementById('msg');m.textContent=t;setTimeout(()=>{if(m.textContent===t)m.textContent=''},2500)};
document.getElementById('copy').addEventListener('click',async()=>{const L=lines();if(!L.length){msg('Saisis au moins une quantité.');return}
const txt='Commande du '+fmtDate(dateEl.value)+'\n\n'+L.map(x=>x.t+'\n'+x.it.map(([p,v,u])=>'- '+p+' : '+v+(u?' '+u:'')).join('\n')).join('\n\n');
try{await navigator.clipboard.writeText(txt);msg('Commande copiée.')}catch(e){const t=document.createElement('textarea');t.value=txt;t.style.position='fixed';t.style.opacity='0';document.body.appendChild(t);t.select();const ok=document.execCommand('copy');t.remove();msg(ok?'Commande copiée.':'Copie impossible ici.')}});
let dl=null;try{window.claude?.use?.('downloads')?.then(d=>{dl=d},()=>{})}catch(e){}
document.getElementById('pdf').addEventListener('click',()=>{const L=lines();if(!L.length){msg('Saisis au moins une quantité.');return}
if(!window.jspdf){msg('Export PDF indisponible.');return}
const doc=new window.jspdf.jsPDF({unit:'mm',format:'a4'});const W=210,M=15;let y=M;
const ink=[43,38,34],mute=[122,112,102],acc=[74,47,28],line=[217,207,194];
const need=h=>{if(y+h>297-M){doc.addPage();y=M}};
doc.setFont('helvetica','bold');doc.setFontSize(20);doc.setTextColor(...ink);doc.text('Feuille de commande',M,y+7);
doc.setFont('helvetica','normal');doc.setFontSize(11);doc.setTextColor(...mute);doc.text('Commande du '+fmtDate(dateEl.value),W-M,y+7,{align:'right'});
y+=11;doc.setDrawColor(...acc);doc.setLineWidth(0.5);doc.line(M,y,W-M,y);y+=6;
L.forEach(x=>{need(18);doc.setFillColor(246,233,211);doc.roundedRect(M,y,W-2*M,8,1.5,1.5,'F');doc.setFont('helvetica','bold');doc.setFontSize(12);doc.setTextColor(...acc);doc.text(x.t,M+3,y+5.6);
doc.setFont('helvetica','normal');doc.setFontSize(9);doc.text(x.it.length+' produit'+(x.it.length>1?'s':''),W-M-3,y+5.6,{align:'right'});y+=10;
doc.setFontSize(11);x.it.forEach(([p,v,u])=>{need(7.5);doc.setTextColor(...ink);doc.text(String(p),M+3,y+5);doc.setFont('helvetica','bold');doc.text(String(v),W-M-32,y+5,{align:'right'});doc.setFont('helvetica','normal');doc.setTextColor(...mute);doc.text(u?String(u):'',W-M-28,y+5);y+=7.5;doc.setDrawColor(...line);doc.setLineWidth(0.2);doc.line(M,y,W-M,y)});y+=6});
const n=doc.getNumberOfPages();for(let i=1;i<=n;i++){doc.setPage(i);doc.setFontSize(8);doc.setTextColor(...mute);doc.text('Page '+i+' / '+n,W-M,297-8,{align:'right'})}
const name='Commande-'+(dateEl.value||today())+'.pdf';
const reset=()=>{CATS.forEach(c=>c.sups.forEach(s=>{if(!inView(c,s))return;s.groups.forEach(g=>g[1].forEach(([p])=>{delete st.q[pid(c,s,p)]}));[0,1].forEach(n=>{const k=pid(c,s,'libre-'+n);const o=st.x[k];if(o){if(o.u)st.x[k]={n:'',q:'',u:o.u};else delete st.x[k]}})}));save();apply();snap()};
if(window.Android&&window.Android.savePdf){window.Android.savePdf(doc.output('datauristring').split(',')[1],name);reset();msg('PDF enregistré, quantités remises à zéro.')}
else if(dl){dl.save({filename:name,data:doc.output('blob')}).then(()=>{reset();msg('PDF téléchargé, quantités remises à zéro.')},()=>msg('Téléchargement annulé.'))}
else{doc.save(name);reset();msg('PDF téléchargé, quantités remises à zéro.')}});
const SUPS=[];CATS.forEach(c=>c.sups.forEach(s=>{let o=SUPS.find(x=>x.n===s.name);if(!o){o={n:s.name,cats:[],bg:c.bg,ink:c.ink};SUPS.push(o)}o.cats.push(c)}));
const filled=(c,s)=>{let n=0;s.groups.forEach(g=>g[1].forEach(([p])=>{const v=st.q[pid(c,s,p)];if(v&&+v>0)n++}));[0,1].forEach(i=>{const o=st.x[pid(c,s,'libre-'+i)];if(o&&o.n&&o.q&&+o.q>0)n++});return n};
const ICONS={cremerie:'<path d="M9 2h6v3l2 3v12a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2V8l2-3z"/><path d="M7 12h10"/>',poissons:'<path d="M2 12c3-5 9-6 14-3l5-3v12l-5-3c-5 3-11 2-14-3z"/><circle cx="7" cy="11" r=".6"/>','fruits-legumes':'<path d="M5 19l9-9a3 3 0 0 1 4 4l-9 9-4-4z"/><path d="M16 8l3-3M15 5l1 3M19 9l-3-1"/>',viandes:'<path d="M15 4a5 5 0 0 1 5 5c0 4-6 6-9 9l-3 1-2-2 1-3c3-3 5-9 8-10z"/><path d="M6 18l-3 3"/>',choucroute:'<path d="M7 3h10v3H7z"/><path d="M6 6h12v13a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2z"/><path d="M9 12h6M9 15h6"/>',economat:'<path d="M3 7l9-4 9 4v10l-9 4-9-4z"/><path d="M3 7l9 4 9-4M12 11v10"/>'};
const LOGOS=__LOGOS__;const FILL={'Pierre Gay':'#3b1701','Terre Azur / Reynaud':'#082c5e'};
const mono=n=>{if(n.includes('/')){const p=n.split('/').map(x=>x.trim());return (p[0][0]+p[1][0]).toUpperCase()}const w=n.replace(/[^\p{L}\s]/gu,' ').split(/\s+/).filter(x=>x&&!/^(la|le|les|de|du|à|a)$/i.test(x));return (w.length>1?w[0][0]+w[1][0]:(w[0]||'?').slice(0,2)).toUpperCase()};
const tile=(attr,ic,name,sub,tot,f,bg,ink)=>`<button class="tile" ${attr} style="--tb:${bg};--tc:${ink}">${f?`<span class="bd">${f} à commander</span>`:''}<span class="ic">${ic}</span><span class="tx"><span class="nm">${esc(name)}</span><span class="sb">${esc(sub)}</span><span class="sb">${tot} produit${tot>1?'s':''}</span></span><span class="ar">›</span></button>`;
const fixFill=()=>document.querySelectorAll('.tile img.fill').forEach(i=>i.parentNode.style.setProperty('--lb',i.dataset.bg));
window.__T={tile,mono,LOGOS,FILL,isDark,fixFill};
const tiles=()=>{const d=isDark();document.getElementById('tsup').innerHTML=SUPS.map((o,i)=>{let tot=0,f=0;CATS.forEach(c=>c.sups.forEach(s=>{if(s.name===o.n){tot+=s.groups.reduce((b,g)=>b+g[1].length,0);f+=filled(c,s)}}));const c=o.cats[0];return tile(`data-sup="${i}"${LOGOS[o.n]?' data-logo':''}`,LOGOS[o.n]?`<img src="${LOGOS[o.n]}" alt=""${FILL[o.n]?` class="fill" data-bg="${FILL[o.n]}"`:''}>`:o.n==='Fournisseur à préciser'?'?':esc(mono(o.n)),o.n,o.cats.map(c=>c.name).join(' · '),tot,f,d?c.dbg:c.bg,d?c.dink:c.ink)}).join('');
document.getElementById('tcat').innerHTML=CATS.map(c=>tile(`data-cat="${c.id}"`,`<svg viewBox="0 0 24 24" aria-hidden="true">${ICONS[c.id]||ICONS.economat}</svg>`,c.name,c.sups.map(s=>s.name).join(' · '),count(c),c.sups.reduce((a,s)=>a+filled(c,s),0),d?c.dbg:c.bg,d?c.dink:c.ink)).join('');fixFill()};
const MAINEL=[document.getElementById('nav'),grid,document.getElementById('recap')];
const show=v=>{view=v;const home=!v;grid.classList.toggle('focus',!!v&&v.t!=='all');document.getElementById('fbar').hidden=home;document.body.classList.toggle('hasbar',!home);document.getElementById('home').hidden=!home;document.getElementById('bar').hidden=home;MAINEL.forEach(e=>e.hidden=home);
if(home){tiles();scrollTo(0,0);return}
document.getElementById('nav').hidden=v.t!=='all';
document.getElementById('vt').textContent=v.t==='sup'?v.v:v.t==='cat'?CATS.find(c=>c.id===v.v).name:'Tous les produits';
document.querySelectorAll('section.cat').forEach(sec=>{const c=CATS.find(x=>x.id===sec.id);let any=false;sec.querySelectorAll('.sup').forEach(d=>{const s=c.sups.find(x=>x.name===d.dataset.s);const ok=inView(c,s);d.hidden=!ok;any=any||ok});sec.hidden=!any});
document.querySelector('#recap h2').textContent=v.t==='all'?'Récapitulatif par fournisseur':'Récapitulatif · '+document.getElementById('vt').textContent;
recap();scrollTo(0,0)};
document.getElementById('home').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.id==='allbtn')show({t:'all'});else if(b.dataset.sup)show({t:'sup',v:SUPS[+b.dataset.sup].n});else if(b.dataset.cat)show({t:'cat',v:b.dataset.cat})});
document.getElementById('back').addEventListener('click',()=>show(null));
document.getElementById('fpdf').addEventListener('click',()=>document.getElementById('pdf').click());
document.getElementById('fcopy').addEventListener('click',()=>document.getElementById('copy').click());
const ask=document.getElementById('ask');
document.getElementById('clear').addEventListener('click',()=>ask.classList.add('show'));
document.getElementById('no').addEventListener('click',()=>ask.classList.remove('show'));
document.getElementById('yes').addEventListener('click',()=>{st.q={};st.x={};save();apply();ask.classList.remove('show');msg('Quantités vidées.');snap()});
if(!st.u)st.u={};if(!st.x)st.x={};
const MODE=m=>{document.getElementById('menu').hidden=m!==null;document.getElementById('cmdwrap').hidden=m!=='cmd';document.getElementById('inv').hidden=m!=='inv';if(m==='cmd')show(view);scrollTo(0,0);window.__mode=m};
document.getElementById('gocmd').addEventListener('click',()=>{view=null;MODE('cmd')});
document.getElementById('goinv').addEventListener('click',()=>MODE('inv'));
document.addEventListener('click',e=>{if(e.target.closest('[data-menu]'))MODE(null)});
const start=d=>{if(d&&d.q)st=Object.assign({q:{},u:{},x:{},date:''},d);if(!st.u)st.u={};if(!st.x)st.x={};apply();show(view);MODE(null)};
window.__reload=window.__reload||{};window.__reload[KEY]=()=>{try{st=Object.assign({q:{},u:{},x:{},date:''},JSON.parse(localStorage.getItem(KEY)||'{}'))}catch(e){}if(!st.u)st.u={};if(!st.x)st.x={};if(!st.q)st.q={};apply();if(window.__mode==='cmd')show(view)};
window.claude?.hot?.ready?window.claude.hot.ready(start):start(window.claude?.hot?.data);
}
</script>
<script>__SYNCJS__</script>
</body></html>'''

import os
jspdf=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'jspdf.umd.min.js')).read().replace('</script','<\\/script')
import base64,glob
ld=os.path.join(sys.argv[1],'logos');logos={os.path.splitext(os.path.basename(f))[0].replace(' - ',' / '):'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob(os.path.join(ld,'*.png')))}
html=html.replace('__LOGOS__',json.dumps(logos,ensure_ascii=False))
invd=json.dumps(json.load(open(os.path.join(sys.argv[1],'inventaire.json'),encoding='utf-8')),ensure_ascii=False).replace('<','\\u003c')
html=html.replace('__INVHTML__',open(os.path.join(sys.argv[1],'inv.html'),encoding='utf-8').read()).replace('__INVJS__',open(os.path.join(sys.argv[1],'inv.js'),encoding='utf-8').read().replace('__INVDATA__',invd))
fbp=os.path.join(sys.argv[1],'firebase.txt');pidv=open(fbp).read().strip() if os.path.exists(fbp) else ''
html=html.replace('__SYNCJS__',open(os.path.join(sys.argv[1],'sync.js'),encoding='utf-8').read().replace('__FBPID__',pidv))
open(sys.argv[2], 'w').write(html.replace('__DATA__', data).replace('__JSPDF__', jspdf))
