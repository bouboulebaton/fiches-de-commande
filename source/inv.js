{
const BASE=__INVDATA__;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const KEY='inventaire-v1';
let st={q:{},x:{},date:''};
try{st=Object.assign(st,JSON.parse(localStorage.getItem(KEY)||'{}'))}catch(e){}
if(!st.q)st.q={};if(!st.x)st.x={};
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(st))}catch(e){}};
const eur=n=>n.toLocaleString('fr-FR',{minimumFractionDigits:2,maximumFractionDigits:2}).replace(/[\u202f\u00a0]/g,' ')+' €';
const pu=n=>n.toLocaleString('fr-FR',{minimumFractionDigits:2,maximumFractionDigits:3});
const id=(s,r)=>(s+'__'+r).toLowerCase().normalize('NFD').replace(/[^a-z0-9]+/g,'-');
const num=v=>{const n=parseFloat(String(v).replace(',','.'));return isFinite(n)?n:0};
let view=null;let q='';
const EKEY='inventaire-edits-v1';
let ed={del:{},mod:{},add:[]};try{Object.assign(ed,JSON.parse(localStorage.getItem(EKEY)||'{}'))}catch(e){}
const saveEd=()=>{try{localStorage.setItem(EKEY,JSON.stringify(ed))}catch(e){}};
const DORDER=['Frais','Viandes','Poissons','Fruits et légumes','Surgelé','Ambiant','Produits ménagers'];const di=d=>{const i=DORDER.indexOf(d);return i<0?99:i};
let INV=[],DOMS=[];
const rebuild=()=>{const all=[];
BASE.forEach(o=>o.g.forEach(([sec,it])=>it.forEach(p=>{const k=id(o.s,p.ref);if(ed.del[k])return;all.push(Object.assign({s:o.s,sec,ref:p.ref,n:p.n,pu:p.pu,u:p.u,c:p.c||'',k},ed.mod[k]||{}))})));
ed.add.forEach(p=>all.push(Object.assign({},p)));
const sups=BASE.map(o=>o.s);all.forEach(p=>{if(!sups.includes(p.s))sups.push(p.s)});
INV=sups.map(s=>{const mine=all.filter(p=>p.s===s);const secs=[...new Set(mine.map(p=>p.sec))].sort((a,b)=>di(a)-di(b));
return {s,g:secs.map(sec=>[sec,mine.filter(p=>p.sec===sec).sort((a,b)=>a.n.localeCompare(b.n,'fr',{sensitivity:'base'}))])}}).filter(o=>o.g.length);
DOMS=[];INV.forEach(o=>o.g.forEach(([sec])=>{if(!DOMS.includes(sec))DOMS.push(sec)}));DOMS.sort((a,b)=>di(a)-di(b))};
rebuild();
const byK=k=>{for(const o of INV)for(const g of o.g)for(const p of g[1])if(p.k===k)return p;return null};
const root=document.getElementById('ilist');
const DCOL={'Produits ménagers':['#E3F1EE','#1F5A50'],'Frais':['#F6E9D3','#5C3A0A'],'Viandes':['#F5E2DC','#6E2A1A'],'Poissons':['#E2EEFA','#0C447C'],'Fruits et légumes':['#E6F0D8','#27500A'],'Surgelé':['#E4F1F6','#14506A'],'Ambiant':['#E6D8C8','#4A2F1C']};
const DICON={'Produits ménagers':'<path d="M9 3h6v3H9z"/><path d="M10 6l-2 4v10a1 1 0 0 0 1 1h6a1 1 0 0 0 1-1V10l-2-4"/><path d="M8 13h8"/><path d="M17 4l3-1M17 6.5h3"/>','Frais':'<path d="M9 2h6v3l2 3v12a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2V8l2-3z"/><path d="M7 12h10"/>','Viandes':'<path d="M15 4a5 5 0 0 1 5 5c0 4-6 6-9 9l-3 1-2-2 1-3c3-3 5-9 8-10z"/><path d="M6 18l-3 3"/>','Poissons':'<path d="M2 12c3-5 9-6 14-3l5-3v12l-5-3c-5 3-11 2-14-3z"/>','Fruits et légumes':'<path d="M5 19l9-9a3 3 0 0 1 4 4l-9 9-4-4z"/><path d="M16 8l3-3M15 5l1 3M19 9l-3-1"/>','Surgelé':'<path d="M12 2v20M4 7l16 10M20 7L4 17"/><path d="M9 3l3 2 3-2M9 21l3-2 3 2"/>','Ambiant':'<path d="M3 7l9-4 9 4v10l-9 4-9-4z"/><path d="M3 7l9 4 9-4M12 11v10"/>'};
const ROWS=()=>{const out=[];INV.forEach(o=>{o.g.forEach(([sec,it])=>it.forEach(p=>out.push({s:o.s,sec,ref:p.ref,n:p.n,pu:p.pu,u:p.u,c:p.c||'',k:p.k})))});return out};
const qty=r=>r.free?num((st.x[r.k]||{}).q):num(st.q[r.k]);
const counted=(f)=>ROWS().filter(r=>f(r)&&qty(r)>0&&(!r.free||r.n)).length;
const homeTiles=()=>{const T=window.__T;if(!T)return;const d=T.isDark();
document.getElementById('isup').innerHTML=INV.map((o,i)=>{const n=o.g.reduce((a,g)=>a+g[1].length,0);const L=T.LOGOS[o.s];const ic=L?`<img src="${L}" alt=""${T.FILL[o.s]?` class="fill" data-bg="${T.FILL[o.s]}"`:''}>`:esc(T.mono(o.s));return T.tile(`data-isup="${i}"${L?' data-logo':''}`,ic,o.s,o.g.map(g=>g[0]).join(' · '),n,counted(r=>r.s===o.s),d?'#2E2A24':'#EFE6D8',d?'#E2C9AE':'#4A2F1C').replace(/(\d+) à commander/,(m,n)=>n+' compté'+(n>1?'s':''))}).join('');
document.getElementById('idom').innerHTML=DOMS.map((dm,i)=>{const n=INV.reduce((a,o)=>a+o.g.filter(g=>g[0]===dm).reduce((b,g)=>b+g[1].length,0),0);const [bg,ink]=DCOL[dm]||DCOL.Ambiant;return T.tile(`data-idom="${i}"`,`<svg viewBox="0 0 24 24" aria-hidden="true">${DICON[dm]||DICON.Ambiant}</svg>`,dm,INV.filter(o=>o.g.some(g=>g[0]===dm)).map(o=>o.s).join(' · '),n,counted(r=>r.sec===dm),bg,ink).replace(/(\d+) à commander/,(m,n)=>n+' compté'+(n>1?'s':''))}).join('');T.fixFill()};
const puV=n=>n?(Math.round(n*100)===n*100?n.toFixed(2):String(Math.round(n*1000)/1000)).replace('.',','):'';
const secOpts=sel=>DORDER.map(d=>`<option${d===sel?' selected':''}>${esc(d)}</option>`).join('');
const rowHtml=(s,p)=>{const k=p.k;return `<tr data-k="${k}" data-t="${esc((p.ref+' '+p.n+' '+p.s).toLowerCase())}"><td class="cs"><input data-e="s" value="${esc(p.s)}" list="isupl" aria-label="Fournisseur ${esc(p.n)}"></td><td class="cd"><select data-e="sec" aria-label="Domaine ${esc(p.n)}">${secOpts(p.sec)}</select></td><td class="cn"><input data-e="n" value="${esc(p.n)}" aria-label="Produit"></td><td class="cc"><input data-e="c" value="${esc(p.c||'')}" placeholder="—" aria-label="Conditionnement ${esc(p.n)}"></td><td class="pu"><input data-e="pu" inputmode="decimal" value="${puV(p.pu)}" placeholder="—" aria-label="Prix ${esc(p.n)}"><small>€${p.u?' / '+esc(p.u):''}</small></td><td class="q"><input type="text" inputmode="decimal" aria-label="Quantité ${esc(p.n)}" data-k="${k}"></td><td class="act"><button class="dots" data-m="${k}" aria-label="Options ${esc(p.n)}">⋮</button></td></tr>`};
const addHtml=(s,sec)=>`<tr class="a" data-as="${esc(s)}" data-asec="${esc(sec)}" data-t=""><td class="cs"><span class="fx">${esc(s)}</span></td><td class="cd"><span class="fx">${esc(sec)}</span></td><td class="cn"><input data-a="n" placeholder="Nouveau produit" aria-label="Nouveau produit"></td><td class="cc"><input data-a="c" placeholder="Cond." aria-label="Conditionnement"></td><td class="pu"><input data-a="pu" inputmode="decimal" placeholder="Prix" aria-label="Prix unitaire"><small>€</small></td><td class="q"><input data-a="q" inputmode="decimal" aria-label="Quantité"></td><td class="act"><button type="button" class="addb">Ajouter</button></td></tr>`;
const card=(title,n,body)=>`<section class="icard"><div class="ih">${esc(title)}<span>${n} produits</span></div><div class="iscroll"><table class="itab"><thead><tr><th class="cs">Fournisseur</th><th class="cd">Domaine</th><th class="cn">Produit</th><th class="cc">Conditionnement</th><th class="pu">Prix</th><th class="q">Quantité</th><th class="act"></th></tr></thead><tbody>${body}</tbody><tfoot><tr><td colspan="5">Valeur comptée · ${esc(title)}</td><td class="ctot"></td><td class="act"></td></tr></tfoot></table></div></section>`;
let render=()=>{const home=!view;document.getElementById('ihome').hidden=!home;document.getElementById('iview').hidden=home;
if(home){root.innerHTML='';homeTiles();fill();return}
let html='';
if(view.t==='dom'){const dm=view.v;document.getElementById('ivt').textContent=dm;
const parts=INV.map(o=>{const g=o.g.find(g=>g[0]===dm);return g?[o.s,g[1]]:null}).filter(Boolean);
html=card(dm,parts.reduce((a,p)=>a+p[1].length,0),parts.map(([s,it])=>`<tr class="sec"><td colspan="7">${esc(s)}</td></tr>`+it.map(p=>rowHtml(s,p)).join('')+addHtml(s,dm)).join(''))}
else{const L=INV.filter(o=>view.t==='all'||o.s===view.v);document.getElementById('ivt').textContent=view.t==='all'?'Tous les produits':view.v;
html=L.map(o=>card(o.s,o.g.reduce((a,g)=>a+g[1].length,0),o.g.map(([sec,it])=>`<tr class="sec"><td colspan="7">${esc(sec)}</td></tr>`+it.map(p=>rowHtml(o.s,p)).join('')+addHtml(o.s,sec)).join(''))).join('')}
root.innerHTML=html+`<datalist id="isupl">${INV.map(o=>`<option value="${esc(o.s)}">`).join('')}</datalist>`;fill();search()};
const fill=()=>{document.getElementById('idate').value=st.date||new Date().toISOString().slice(0,10);
root.querySelectorAll('.q input[data-k]').forEach(i=>{i.value=st.q[i.dataset.k]??''});
root.querySelectorAll('input[data-x]').forEach(i=>{i.value=(st.x[i.dataset.x]||{})[i.dataset.f]??''});calc()};
const calc=()=>{const R=ROWS();let tot=0,n=0;const by={};
R.forEach(r=>{const qv=qty(r);const v=qv*r.pu;const tr=root.querySelector(`tr[data-k="${r.k}"]`);const on=qv>0&&(!r.free||r.n);if(on){tot+=v;n++;by[r.s]=(by[r.s]||0)+v}
if(tr){tr.classList.toggle('on',on);tr.dataset.v=on?v:0}});
root.querySelectorAll('.icard').forEach(c=>{let t=0;c.querySelectorAll('tbody tr.on').forEach(tr=>{t+=num(tr.dataset.v)});c.querySelector('.ctot').textContent=eur(t)});
document.getElementById('itot').innerHTML=`<b>${eur(tot)}</b> · ${n} produit${n>1?'s':''} compté${n>1?'s':''}`};
const doAdd=tr=>{const g=f=>tr.querySelector(`[data-a="${f}"]`);const n=g('n').value.trim();if(!n){g('n').focus();return}
const k='main-'+Date.now().toString(36)+Math.random().toString(36).slice(2,5);ed.add.push({k,s:tr.dataset.as,sec:tr.dataset.asec,ref:'',n,pu:num(g('pu').value),u:'',c:g('c').value.trim()});saveEd();
const qv=g('q').value.trim();if(qv)st.q[k]=qv;save();const sel=`tr.a[data-as="${CSS.escape(tr.dataset.as)}"][data-asec="${CSS.escape(tr.dataset.asec)}"] [data-a="n"]`;afterEdit();const nx=root.querySelector(sel);if(nx)nx.focus()};
root.addEventListener('click',e=>{const b=e.target.closest('.addb');if(b)doAdd(b.closest('tr.a'))});
root.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.closest('tr.a')){e.preventDefault();doAdd(e.target.closest('tr.a'))}});
const migX=()=>{const ks=Object.keys(st.x||{});if(!ks.length)return;let ch=0;ks.forEach(x=>{const o=st.x[x];if(o&&o.n){const sup=INV.find(v=>x===id(v.s,'libre-0')||x===id(v.s,'libre-1'));if(sup){const k='main-'+Date.now().toString(36)+Math.random().toString(36).slice(2,5);ed.add.push({k,s:sup.s,sec:sup.g.length?sup.g[sup.g.length-1][0]:'Ambiant',ref:o.ref||'',n:o.n,pu:num(o.pu),u:'',c:o.c||''});if(o.q)st.q[k]=o.q;ch=1}}delete st.x[x]});if(ch){saveEd();rebuild()}save()};
migX();
const search=()=>{const t=q.trim().toLowerCase();root.querySelectorAll('tbody tr:not(.sec)').forEach(tr=>{tr.hidden=!!t&&!tr.classList.contains('a')&&!tr.dataset.t.includes(t)})};
root.addEventListener('input',e=>{const i=e.target;if(i.dataset.k){if(i.value==='')delete st.q[i.dataset.k];else st.q[i.dataset.k]=i.value}else if(i.dataset.x){const o=st.x[i.dataset.x]||{};o[i.dataset.f]=i.value;if(!o.ref&&!o.n&&!o.pu&&!o.q&&!o.c)delete st.x[i.dataset.x];else st.x[i.dataset.x]=o}save();calc()});
root.addEventListener('change',e=>{const i=e.target;const f=i.dataset.e;if(!f)return;const tr=i.closest('tr');const k=tr.dataset.k;const p=byK(k);if(!p)return;
const v={s:p.s,sec:p.sec,ref:p.ref,n:p.n,pu:p.pu,u:p.u,c:p.c||''};let val=i.value.trim();
if(f==='pu')v.pu=num(val);else if(f==='c')v.c=val;else{if(!val){i.value=p[f];return}v[f]=val}
const a=ed.add.find(x=>x.k===k);if(a)Object.assign(a,v);else ed.mod[k]=v;saveEd();
if(f==='s'||f==='sec')afterEdit();else{rebuild();tr.dataset.t=(v.ref+' '+v.n+' '+v.s).toLowerCase();if(f==='pu')i.value=puV(v.pu);calc()}});
document.getElementById('ihome').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.id==='iall')view={t:'all'};else if(b.dataset.isup)view={t:'sup',v:INV[+b.dataset.isup].s};else if(b.dataset.idom)view={t:'dom',v:DOMS[+b.dataset.idom]};else return;q='';document.getElementById('isearch').value='';render();scrollTo(0,0)});
document.getElementById('iback').addEventListener('click',()=>{view=null;render();scrollTo(0,0)});
document.getElementById('goinv').addEventListener('click',()=>{view=null;render()});
document.getElementById('isearch').addEventListener('input',e=>{q=e.target.value;search()});
document.getElementById('idate').addEventListener('input',e=>{st.date=e.target.value;save()});
const iask=document.getElementById('iask');
document.getElementById('iclear').addEventListener('click',()=>iask.classList.add('show'));
document.getElementById('ino').addEventListener('click',()=>iask.classList.remove('show'));
document.getElementById('iyes').addEventListener('click',()=>{st.q={};st.x={};save();fill();iask.classList.remove('show')});
let dl=null;try{window.claude?.use?.('downloads')?.then(d=>{dl=d},()=>{})}catch(e){}
const fmtD=s=>{if(!s)return '';const [y,m,d]=s.split('-');return d+'/'+m+'/'+y};
const recordInv=()=>{const R=ROWS().filter(r=>qty(r)>0&&(!r.free||r.n));if(!R.length)return;const d=document.getElementById('idate').value||new Date().toISOString().slice(0,10);
let o={};try{o=JSON.parse(localStorage.getItem('inv-hist-v1')||'{}')||{}}catch(e){}if(!o.o||typeof o.o!=='object')o.o={};
const L=R.map(r=>({s:r.s,sec:r.free?'':r.sec,ref:r.ref||'',n:r.n,u:r.u||'',pu:+r.pu||0,q:qty(r)}));o.o['inv-'+d]={d,at:Date.now(),L,tot:L.reduce((a,r)=>a+r.pu*r.q,0)};try{localStorage.setItem('inv-hist-v1',JSON.stringify(o))}catch(e){}};
const inVw=r=>!view||view.t==='all'||(view.t==='sup'?r.s===view.v:r.sec===view.v);
const expRows=()=>ROWS().filter(r=>inVw(r)&&(!r.free||r.n));
const doPdf=()=>{if(!window.jspdf)return;const R=expRows();if(!R.length)return;recordInv();
const doc=new window.jspdf.jsPDF({unit:'mm',format:'a4'});const W=210,M=12;let y=M;
const ink=[43,38,34],mute=[122,112,102],acc=[47,47,47],gold=[198,158,33],line=[220,210,190];
const X={s:M+2,d:M+30,n:M+60,c:W-M-82,pu:W-M-44,q:W-M-22};
const head=()=>{doc.setFont('helvetica','bold');doc.setFontSize(7.5);doc.setTextColor(...mute);doc.text('FOURNISSEUR',X.s,y+4);doc.text('DOMAINE',X.d,y+4);doc.text('PRODUIT',X.n,y+4);doc.text('CONDITIONNEMENT',X.c,y+4);doc.text('PRIX',X.pu+18,y+4,{align:'right'});doc.text('QUANTITÉ',X.q+9,y+4,{align:'center'});y+=6;doc.setDrawColor(...gold);doc.setLineWidth(0.3);doc.line(M,y,W-M,y)};
const need=h=>{if(y+h>297-M-6){doc.addPage();y=M;head()}};
doc.setFont('helvetica','bold');doc.setFontSize(20);doc.setTextColor(...ink);doc.text('Inventaire',M,y+7);
doc.setFont('helvetica','normal');doc.setFontSize(11);doc.setTextColor(...mute);doc.text('Inventaire du '+fmtD(document.getElementById('idate').value),W-M,y+7,{align:'right'});
y+=11;doc.setDrawColor(...gold);doc.setLineWidth(0.6);doc.line(M,y,W-M,y);y+=4;head();
let grand=0,cnt=0;const box=(x,yy,w)=>{doc.setDrawColor(...line);doc.setLineWidth(0.25);doc.rect(x,yy+0.8,w,5)};
R.forEach(r=>{need(7.5);const qv=qty(r);doc.setFontSize(8.5);doc.setFont('helvetica','normal');doc.setTextColor(...mute);
doc.text(doc.splitTextToSize(String(r.s),X.d-X.s-2)[0],X.s,y+4.6);doc.text(doc.splitTextToSize(r.free?'':String(r.sec),X.n-X.d-2)[0],X.d,y+4.6);
doc.setTextColor(...ink);doc.setFontSize(9.5);doc.text(doc.splitTextToSize(String(r.n),X.c-X.n-3)[0],X.n,y+4.6);if(r.c){doc.setFontSize(8);doc.setTextColor(...mute);doc.text(doc.splitTextToSize(String(r.c),X.pu-X.c-2)[0],X.c,y+4.6);doc.setTextColor(...ink)}
if(r.pu){doc.setFontSize(8.5);doc.text(pu(r.pu)+' €'+(r.u?' / '+r.u:''),X.pu+18,y+4.6,{align:'right'})}else box(X.pu+1,y,17);
if(qv>0){doc.setFont('helvetica','bold');doc.setFontSize(10);doc.text(String(qv).replace('.',','),X.q+9,y+4.6,{align:'center'});grand+=qv*(r.pu||0);cnt++}else box(X.q+1,y,16);
y+=6.8;doc.setDrawColor(...line);doc.setLineWidth(0.15);doc.line(M,y,W-M,y)});
if(cnt){need(12);y+=6;doc.setFontSize(12);doc.setFont('helvetica','bold');doc.setTextColor(...acc);doc.text('Valeur du stock compté ('+cnt+' produit'+(cnt>1?'s':'')+')',M+2,y);doc.text(eur(grand),W-M-2,y,{align:'right'})}
const n=doc.getNumberOfPages();for(let i=1;i<=n;i++){doc.setPage(i);doc.setFont('helvetica','normal');doc.setFontSize(8);doc.setTextColor(...mute);doc.text('Page '+i+' / '+n,W-M,297-6,{align:'right'})}
const name='Inventaire-'+(document.getElementById('idate').value||'')+'.pdf';
const ok=t=>{const el=document.getElementById('itot');el.innerHTML=t;setTimeout(calc,2500)};
if(window.Android&&window.Android.savePdf){window.Android.savePdf(doc.output('datauristring').split(',')[1],name);ok('PDF enregistré dans Téléchargements.')}
else if(dl){dl.save({filename:name,data:doc.output('blob')}).then(()=>ok('PDF téléchargé.'),()=>ok('Téléchargement annulé.'))}
else{doc.save(name);ok('PDF téléchargé.')}};
const CRC=(()=>{const t=new Uint32Array(256);for(let n=0;n<256;n++){let c=n;for(let k=0;k<8;k++)c=c&1?0xEDB88320^(c>>>1):c>>>1;t[n]=c>>>0}return b=>{let c=0xFFFFFFFF;for(let i=0;i<b.length;i++)c=t[(c^b[i])&255]^(c>>>8);return (c^0xFFFFFFFF)>>>0}})();
const zip=files=>{const enc=new TextEncoder();const parts=[],cen=[];let off=0;
files.forEach(([name,txt])=>{const nb=enc.encode(name),d=enc.encode(txt),crc=CRC(d);const h=new DataView(new ArrayBuffer(30));
h.setUint32(0,0x04034b50,true);h.setUint16(4,20,true);h.setUint16(8,0,true);h.setUint32(14,crc,true);h.setUint32(18,d.length,true);h.setUint32(22,d.length,true);h.setUint16(26,nb.length,true);
parts.push(new Uint8Array(h.buffer),nb,d);const c=new DataView(new ArrayBuffer(46));c.setUint32(0,0x02014b50,true);c.setUint16(4,20,true);c.setUint16(6,20,true);c.setUint32(16,crc,true);c.setUint32(20,d.length,true);c.setUint32(24,d.length,true);c.setUint16(28,nb.length,true);c.setUint32(42,off,true);
cen.push(new Uint8Array(c.buffer),nb);off+=30+nb.length+d.length});
const cs=cen.reduce((a,x)=>a+x.length,0);const e=new DataView(new ArrayBuffer(22));e.setUint32(0,0x06054b50,true);e.setUint16(8,files.length,true);e.setUint16(10,files.length,true);e.setUint32(12,cs,true);e.setUint32(16,off,true);
return new Blob([...parts,...cen,new Uint8Array(e.buffer)],{type:'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'})};
const xe=v=>String(v).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])).replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g,'');
const doXlsx=()=>{const R=expRows();
if(!R.length){document.getElementById('itot').innerHTML='Saisis au moins une quantité.';setTimeout(calc,2000);return}recordInv();
const col=i=>String.fromCharCode(65+i);const S=(c,r,v,st)=>`<c r="${col(c)}${r}" t="inlineStr"${st?` s="${st}"`:''}><is><t xml:space="preserve">${xe(v)}</t></is></c>`;const N=(c,r,v,st)=>`<c r="${col(c)}${r}"${st?` s="${st}"`:''}><v>${v}</v></c>`;const Fm=(c,r,f,st)=>`<c r="${col(c)}${r}"${st?` s="${st}"`:''}><f>${f}</f></c>`;
const d=document.getElementById('idate').value;const rows=[];let r=1;
rows.push(`<row r="${r}">${S(0,r,'Inventaire du '+fmtD(d),1)}</row>`);r+=2;
const H=['Fournisseur','Domaine','Produit','Conditionnement','Prix unitaire (€ HT)','Unité de prix','Quantité','Valeur (€ HT)'];rows.push(`<row r="${r}">${H.map((h,i)=>S(i,r,h,1)).join('')}</row>`);const first=r+1;r++;
const dom=x=>x.free?'Autres':x.sec;
R.forEach(x=>{const qv=qty(x);const val=qv>0&&x.pu?Math.round(qv*x.pu*100)/100:0;rows.push(`<row r="${r}">${S(0,r,x.s)}${S(1,r,dom(x))}${S(2,r,x.n)}${S(3,r,x.c||'')}${x.pu?N(4,r,+x.pu,2):''}${S(5,r,x.u||'')}${qv>0?N(6,r,qv,4):''}${val?`<c r="H${r}" s="2"><f>E${r}*G${r}</f><v>${val}</v></c>`:''}</row>`);r++});
const last=r-1;r++;rows.push(`<row r="${r}">${S(2,r,'Valeur du stock compté',1)}${Fm(7,r,`SUM(H${first}:H${last})`,3)}</row>`);
const sheet=`<?xml version="1.0" encoding="UTF-8" standalone="yes"?><worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetViews><sheetView workbookViewId="0"><pane ySplit="${first-1}" topLeftCell="A${first}" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews><cols><col min="1" max="1" width="20" customWidth="1"/><col min="2" max="2" width="18" customWidth="1"/><col min="3" max="3" width="46" customWidth="1"/><col min="4" max="4" width="20" customWidth="1"/><col min="5" max="5" width="16" customWidth="1"/><col min="6" max="6" width="14" customWidth="1"/><col min="7" max="7" width="12" customWidth="1"/><col min="8" max="8" width="16" customWidth="1"/></cols><sheetData>${rows.join('')}</sheetData><autoFilter ref="A${first-1}:H${last}"/></worksheet>`;
const NS='http://schemas.openxmlformats.org/spreadsheetml/2006/main',RNS='http://schemas.openxmlformats.org/officeDocument/2006/relationships',RT='http://schemas.openxmlformats.org/officeDocument/2006/relationships/';
const srt=a=>[...new Set(a)].sort((a,b)=>a.localeCompare(b,'fr',{sensitivity:'base'}));
const LS=[srt(R.map(x=>x.s)),srt(R.map(dom)),srt(R.map(x=>x.n))];
const nums=a=>{a=a.filter(v=>v>0);return a.length?`<sharedItems containsSemiMixedTypes="0" containsString="0" containsNumber="1" containsBlank="1" minValue="${Math.min(...a)}" maxValue="${Math.max(...a)}"/>`:'<sharedItems containsBlank="1"/>'};
const strF=(n,L)=>`<cacheField name="${xe(n)}" numFmtId="0"><sharedItems count="${L.length}">${L.map(v=>`<s v="${xe(v)}"/>`).join('')}</sharedItems></cacheField>`;
const cache=`<?xml version="1.0" encoding="UTF-8" standalone="yes"?><pivotCacheDefinition xmlns="${NS}" xmlns:r="${RNS}" saveData="0" refreshOnLoad="1" createdVersion="6" refreshedVersion="6" minRefreshableVersion="3" recordCount="0"><cacheSource type="worksheet"><worksheetSource ref="A${first-1}:H${last}" sheet="Inventaire"/></cacheSource><cacheFields count="8">${strF(H[0],LS[0])}${strF(H[1],LS[1])}${strF(H[2],LS[2])}<cacheField name="${xe(H[3])}" numFmtId="0"><sharedItems containsBlank="1"/></cacheField><cacheField name="${xe(H[4])}" numFmtId="0">${nums(R.map(x=>+x.pu||0))}</cacheField><cacheField name="${xe(H[5])}" numFmtId="0"><sharedItems containsBlank="1"/></cacheField><cacheField name="${xe(H[6])}" numFmtId="0">${nums(R.map(qty))}</cacheField><cacheField name="${xe(H[7])}" numFmtId="0">${nums(R.map(x=>qty(x)*(x.pu||0)))}</cacheField></cacheFields></pivotCacheDefinition>`;
const pivot=(nm,fi)=>{const L=LS[fi];const pf=[0,1,2,3,4,5,6,7].map(i=>{if(i===fi)return `<pivotField axis="axisRow" showAll="0"><items count="${L.length+1}">${L.map((v,j)=>`<item sd="0" x="${j}"/>`).join('')}<item t="default"/></items></pivotField>`;if(i===2)return `<pivotField axis="axisRow" showAll="0"><items count="${LS[2].length+1}">${LS[2].map((v,j)=>`<item x="${j}"/>`).join('')}<item t="default"/></items></pivotField>`;if(i>=6)return '<pivotField dataField="1" showAll="0"/>';return '<pivotField showAll="0"/>'}).join('');
const n=L.length;return `<?xml version="1.0" encoding="UTF-8" standalone="yes"?><pivotTableDefinition xmlns="${NS}" name="${nm}" cacheId="1" applyNumberFormats="0" applyBorderFormats="0" applyFontFormats="0" applyPatternFormats="0" applyAlignmentFormats="0" applyWidthHeightFormats="1" dataCaption="Valeurs" updatedVersion="6" minRefreshableVersion="3" useAutoFormatting="1" itemPrintTitles="1" createdVersion="6" indent="0" outline="1" outlineData="1" multipleFieldFilters="0" rowHeaderCaption="${fi===0?'Fournisseur':'Domaine'}"><location ref="A3:C${4+n}" firstHeaderRow="0" firstDataRow="1" firstDataCol="1"/><pivotFields count="8">${pf}</pivotFields><rowFields count="2"><field x="${fi}"/><field x="2"/></rowFields><rowItems count="${n+1}">${L.map((v,j)=>`<i><x v="${j}"/></i>`).join('')}<i t="grand"><x/></i></rowItems><colFields count="1"><field x="-2"/></colFields><colItems count="2"><i><x/></i><i i="1"><x v="1"/></i></colItems><dataFields count="2"><dataField name="Quantité totale" fld="6" baseField="0" baseItem="0"/><dataField name="Valeur (€ HT) " fld="7" baseField="0" baseItem="0" numFmtId="164"/></dataFields><pivotTableStyleInfo name="PivotStyleLight16" showRowHeaders="1" showColHeaders="1" showRowStripes="0" showColStripes="0" showLastColumn="1"/></pivotTableDefinition>`};
const psheet=t=>`<?xml version="1.0" encoding="UTF-8" standalone="yes"?><worksheet xmlns="${NS}"><cols><col min="1" max="1" width="48" customWidth="1"/><col min="2" max="3" width="18" customWidth="1"/></cols><sheetData><row r="1"><c r="A1" t="inlineStr" s="1"><is><t>${xe(t)}</t></is></c></row></sheetData></worksheet>`;
const prel=n=>`<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="${RT}pivotTable" Target="../pivotTables/pivotTable${n}.xml"/></Relationships>`;
const ptrel=`<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="${RT}pivotCacheDefinition" Target="../pivotCache/pivotCacheDefinition1.xml"/></Relationships>`;
const styles=`<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><numFmts count="2"><numFmt numFmtId="164" formatCode="#,##0.00\ &quot;€&quot;"/><numFmt numFmtId="165" formatCode="0.###"/></numFmts><fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><name val="Calibri"/></font></fonts><fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills><borders count="1"><border/></borders><cellStyleXfs count="1"><xf/></cellStyleXfs><cellXfs count="5"><xf/><xf fontId="1" applyFont="1"/><xf numFmtId="164" applyNumberFormat="1"/><xf numFmtId="164" fontId="1" applyNumberFormat="1" applyFont="1"/><xf numFmtId="165" applyNumberFormat="1"/></cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>`;
const blob=zip([['[Content_Types].xml','<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/><Override PartName="/xl/worksheets/sheet2.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/worksheets/sheet3.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/pivotCache/pivotCacheDefinition1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.pivotCacheDefinition+xml"/><Override PartName="/xl/pivotTables/pivotTable1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.pivotTable+xml"/><Override PartName="/xl/pivotTables/pivotTable2.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.pivotTable+xml"/></Types>'],
['_rels/.rels','<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>'],
['xl/workbook.xml','<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet name="Inventaire" sheetId="1" r:id="rId1"/><sheet name="TCD Fournisseurs" sheetId="2" r:id="rId4"/><sheet name="TCD Domaines" sheetId="3" r:id="rId5"/></sheets><definedNames><definedName name="_xlnm._FilterDatabase" localSheetId="0" hidden="1">Inventaire!$A$'+(first-1)+':$H$'+last+'</definedName></definedNames><pivotCaches><pivotCache cacheId="1" r:id="rId3"/></pivotCaches></workbook>'],
['xl/_rels/workbook.xml.rels','<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/><Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/pivotCacheDefinition" Target="pivotCache/pivotCacheDefinition1.xml"/><Relationship Id="rId4" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet2.xml"/><Relationship Id="rId5" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet3.xml"/></Relationships>'],
['xl/worksheets/sheet1.xml',sheet],['xl/styles.xml',styles],['xl/worksheets/sheet2.xml',psheet('Inventaire par fournisseur (cliquer sur + pour voir les produits)')],['xl/worksheets/sheet3.xml',psheet('Inventaire par domaine (cliquer sur + pour voir les produits)')],['xl/worksheets/_rels/sheet2.xml.rels',prel(1)],['xl/worksheets/_rels/sheet3.xml.rels',prel(2)],['xl/pivotTables/pivotTable1.xml',pivot('TCD_Fournisseurs',0)],['xl/pivotTables/pivotTable2.xml',pivot('TCD_Domaines',1)],['xl/pivotTables/_rels/pivotTable1.xml.rels',ptrel],['xl/pivotTables/_rels/pivotTable2.xml.rels',ptrel],['xl/pivotCache/pivotCacheDefinition1.xml',cache]]);
const name='Inventaire-'+(d||'')+'.xlsx';const ok=t=>{const el=document.getElementById('itot');el.innerHTML=t;setTimeout(calc,2500)};
if(window.Android&&window.Android.saveFile){const fr=new FileReader();fr.onload=()=>{window.Android.saveFile(String(fr.result).split(',')[1],name,blob.type);ok('Fichier Excel enregistré dans Téléchargements.')};fr.readAsDataURL(blob)}
else if(dl){dl.save({filename:name,data:blob}).then(()=>ok('Fichier Excel téléchargé.'),()=>ok('Téléchargement annulé.'))}
else{const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},1000);ok('Fichier Excel téléchargé.')}};
const xm=document.getElementById('ixmenu');
document.getElementById('ipdf').addEventListener('click',e=>{e.stopPropagation();xm.hidden=!xm.hidden});
xm.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;xm.hidden=true;if(b.dataset.x==='pdf')doPdf();else doXlsx()});
document.addEventListener('click',e=>{if(!xm.hidden&&!xm.contains(e.target))xm.hidden=true});

const menu=document.getElementById('imenu'),form=document.getElementById('iform');let mk=null,fm=null;
const closeMenu=()=>{menu.hidden=true;menu.classList.remove('ask');mk=null};
root.addEventListener('click',e=>{const b=e.target.closest('.dots');if(!b)return;e.stopPropagation();if(mk===b.dataset.m&&!menu.hidden){closeMenu();return}
mk=b.dataset.m;menu.classList.remove('ask');menu.hidden=false;const r=b.getBoundingClientRect();const h=menu.offsetHeight,w=menu.offsetWidth;
menu.style.top=Math.max(8,(r.bottom+h+8>innerHeight?r.top-h-4:r.bottom+4))+'px';menu.style.right=Math.max(8,innerWidth-r.right)+'px'});
document.addEventListener('click',e=>{if(!menu.hidden&&!menu.contains(e.target))closeMenu()});
addEventListener('scroll',()=>{if(!menu.hidden)closeMenu()},{passive:true});
const delK=k=>{const a=ed.add.findIndex(p=>p.k===k);if(a>=0)ed.add.splice(a,1);else{ed.del[k]=1;delete ed.mod[k]}delete st.q[k];save();saveEd()};
menu.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const k=mk;e.stopPropagation();
if(b.dataset.a==='del'){menu.classList.add('ask');return}
if(b.dataset.a==='no'){menu.classList.remove('ask');return}
if(b.dataset.a==='yes'){delK(k);closeMenu();afterEdit();return}
closeMenu();openForm(b.dataset.a,k)});
const F=n=>form.querySelector(`[name="${n}"]`);
const openForm=(mode,k)=>{fm={mode,k};const p=k?byK(k):{s:view&&view.t==='sup'?view.v:(INV[0]||{}).s||'',sec:view&&view.t==='dom'?view.v:'Frais',ref:'',n:'',pu:'',u:'kg',c:''};
document.getElementById('isups').innerHTML=INV.map(o=>`<option value="${esc(o.s)}">`).join('');
const us=new Set();INV.forEach(o=>o.g.forEach(g=>g[1].forEach(x=>us.add(x.u))));document.getElementById('iunits').innerHTML=[...us].filter(Boolean).sort().map(u=>`<option value="${esc(u)}">`).join('');
F('sec').innerHTML=DORDER.map(d=>`<option${d===p.sec?' selected':''}>${esc(d)}</option>`).join('');
F('s').value=p.s;F('ref').value=p.ref;F('n').value=p.n;F('pu').value=p.pu===''?'':String(p.pu).replace('.',',');F('u').value=p.u;F('c').value=p.c||'';
form.querySelector('h3').textContent=mode==='add'?'Ajouter un produit':mode==='move'?'Déplacer « '+p.n+' »':'Modifier le produit';
form.classList.toggle('move',mode==='move');form.querySelector('.err').textContent='';form.hidden=false;(mode==='move'?F('s'):F('n')).focus()};
const afterEdit=()=>{rebuild();if(view&&view.t==='sup'&&!INV.some(o=>o.s===view.v))view=null;if(view&&view.t==='dom'&&!DOMS.includes(view.v))view=null;render()};
form.addEventListener('submit',e=>{e.preventDefault();const v={s:F('s').value.trim(),sec:F('sec').value,ref:F('ref').value.trim(),n:F('n').value.trim(),pu:num(F('pu').value),u:F('u').value.trim(),c:F('c').value.trim()};
if(!v.s||!v.n){form.querySelector('.err').textContent='Indique au moins le fournisseur et le nom du produit.';return}
if(fm.mode==='add'){ed.add.push(Object.assign({k:'main-'+Date.now().toString(36)},v))}
else{const a=ed.add.find(p=>p.k===fm.k);if(a)Object.assign(a,v);else ed.mod[fm.k]=v}
saveEd();form.hidden=true;afterEdit()});
document.getElementById('icancel').addEventListener('click',()=>{form.hidden=true});
form.addEventListener('click',e=>{if(e.target===form)form.hidden=true});
document.querySelectorAll('[data-iadd]').forEach(b=>b.addEventListener('click',()=>openForm('add',null)));
const ireset=document.getElementById('ireset');const showReset=()=>{ireset.hidden=!(ed.add.length||Object.keys(ed.del).length||Object.keys(ed.mod).length)};
ireset.addEventListener('click',()=>{if(ireset.dataset.c){ed={del:{},mod:{},add:[]};saveEd();delete ireset.dataset.c;ireset.textContent='Annuler toutes mes modifications de la liste';afterEdit()}else{ireset.dataset.c=1;ireset.textContent='Confirmer : revenir à la liste d\'origine ?';setTimeout(()=>{delete ireset.dataset.c;ireset.textContent='Annuler toutes mes modifications de la liste'},4000)}});
window.__reload=window.__reload||{};window.__reload[KEY]=window.__reload[EKEY]=()=>{try{st=Object.assign({q:{},x:{},date:''},JSON.parse(localStorage.getItem(KEY)||'{}'))}catch(e){}if(!st.q)st.q={};if(!st.x)st.x={};
try{ed=Object.assign({del:{},mod:{},add:[]},JSON.parse(localStorage.getItem(EKEY)||'{}'))}catch(e){}if(!ed.del)ed.del={};if(!ed.mod)ed.mod={};if(!Array.isArray(ed.add))ed.add=[];afterEdit()};
const _render=render;render=()=>{_render();showReset()};
render();
}