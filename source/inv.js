{
const INV=__INVDATA__;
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
let filt='';let q='';
const root=document.getElementById('ilist');
const ROWS=()=>{const out=[];INV.forEach(o=>{o.g.forEach(([sec,it])=>it.forEach(p=>out.push({s:o.s,sec,ref:p.ref,n:p.n,pu:p.pu,u:p.u,k:id(o.s,p.ref)})));[0,1].forEach(i=>{const k=id(o.s,'libre-'+i);const x=st.x[k]||{};out.push({s:o.s,sec:'Autres',ref:x.ref||'',n:x.n||'',pu:num(x.pu),u:'',k,free:true})})});return out};
const qty=r=>r.free?num((st.x[r.k]||{}).q):num(st.q[r.k]);
const render=()=>{
document.getElementById('ichips').innerHTML=['Tous',...INV.map(o=>o.s)].map(n=>`<button data-f="${n==='Tous'?'':esc(n)}" class="${(n==='Tous'?'':n)===filt?'on':''}">${esc(n)}</button>`).join('');
root.innerHTML=INV.filter(o=>!filt||o.s===filt).map(o=>{const n=o.g.reduce((a,g)=>a+g[1].length,0);
return `<section class="icard" data-s="${esc(o.s)}"><div class="ih">${esc(o.s)}<span>${n} produits</span></div><table class="itab"><thead><tr><th class="ref">Réf.</th><th>Produit</th><th class="pu">Prix unitaire</th><th class="q">Quantité</th><th class="val">Valeur</th></tr></thead><tbody>`+
o.g.map(([sec,it])=>`<tr class="sec"><td colspan="5">${esc(sec)}</td></tr>`+it.map(p=>{const k=id(o.s,p.ref);return `<tr data-k="${k}" data-t="${esc((p.ref+' '+p.n).toLowerCase())}"><td class="ref">${esc(p.ref)}</td><td>${esc(p.n)}</td><td class="pu">${pu(p.pu)} €<small> / ${esc(p.u)}</small></td><td class="q"><input type="text" inputmode="decimal" aria-label="Quantité ${esc(p.n)}" data-k="${k}"></td><td class="val"></td></tr>`}).join('')).join('')+
`<tr class="sec"><td colspan="5">Autres produits</td></tr>`+[0,1].map(i=>{const k=id(o.s,'libre-'+i);return `<tr class="x" data-k="${k}" data-t=""><td class="ref"><input data-f="ref" data-x="${k}" placeholder="Réf." aria-label="Référence"></td><td><input data-f="n" data-x="${k}" placeholder="Autre produit" aria-label="Produit"></td><td class="pu"><input data-f="pu" data-x="${k}" inputmode="decimal" placeholder="Prix" aria-label="Prix unitaire"></td><td class="q"><input data-f="q" data-x="${k}" inputmode="decimal" aria-label="Quantité"></td><td class="val"></td></tr>`}).join('')+
`</tbody><tfoot><tr><td colspan="4">Total ${esc(o.s)}</td><td class="val" data-tot="${esc(o.s)}"></td></tr></tfoot></table></section>`}).join('');
fill();search()};
const fill=()=>{document.getElementById('idate').value=st.date||new Date().toISOString().slice(0,10);
root.querySelectorAll('.q input[data-k]').forEach(i=>{i.value=st.q[i.dataset.k]??''});
root.querySelectorAll('input[data-x]').forEach(i=>{i.value=(st.x[i.dataset.x]||{})[i.dataset.f]??''});calc()};
const calc=()=>{const R=ROWS();let tot=0,n=0;const by={};
R.forEach(r=>{const qv=qty(r);const v=qv*r.pu;const tr=root.querySelector(`tr[data-k="${r.k}"]`);const on=qv>0&&(!r.free||r.n);if(on){tot+=v;n++;by[r.s]=(by[r.s]||0)+v}
if(tr){tr.classList.toggle('on',on);tr.querySelector('.val').textContent=on&&r.pu?eur(v):''}});
root.querySelectorAll('[data-tot]').forEach(td=>td.textContent=eur(by[td.dataset.tot]||0));
document.getElementById('itot').innerHTML=`<b>${eur(tot)}</b> · ${n} produit${n>1?'s':''} compté${n>1?'s':''}`};
const search=()=>{const t=q.trim().toLowerCase();root.querySelectorAll('tbody tr:not(.sec)').forEach(tr=>{tr.hidden=!!t&&!tr.classList.contains('x')&&!tr.dataset.t.includes(t)})};
root.addEventListener('input',e=>{const i=e.target;if(i.dataset.k){if(i.value==='')delete st.q[i.dataset.k];else st.q[i.dataset.k]=i.value}else if(i.dataset.x){const o=st.x[i.dataset.x]||{};o[i.dataset.f]=i.value;if(!o.ref&&!o.n&&!o.pu&&!o.q)delete st.x[i.dataset.x];else st.x[i.dataset.x]=o}save();calc()});
document.getElementById('ichips').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;filt=b.dataset.f;render()});
document.getElementById('isearch').addEventListener('input',e=>{q=e.target.value;search()});
document.getElementById('idate').addEventListener('input',e=>{st.date=e.target.value;save()});
const iask=document.getElementById('iask');
document.getElementById('iclear').addEventListener('click',()=>iask.classList.add('show'));
document.getElementById('ino').addEventListener('click',()=>iask.classList.remove('show'));
document.getElementById('iyes').addEventListener('click',()=>{st.q={};st.x={};save();fill();iask.classList.remove('show')});
let dl=null;try{window.claude?.use?.('downloads')?.then(d=>{dl=d},()=>{})}catch(e){}
const fmtD=s=>{if(!s)return '';const [y,m,d]=s.split('-');return d+'/'+m+'/'+y};
document.getElementById('ipdf').addEventListener('click',()=>{if(!window.jspdf)return;
const R=ROWS().filter(r=>qty(r)>0&&(!r.free||r.n));if(!R.length){document.getElementById('itot').innerHTML='Saisis au moins une quantité.';setTimeout(calc,2000);return}
const doc=new window.jspdf.jsPDF({unit:'mm',format:'a4'});const W=210,M=14;let y=M;
const ink=[43,38,34],mute=[122,112,102],acc=[74,47,28],line=[217,207,194];
const need=h=>{if(y+h>297-M-6){doc.addPage();y=M;head()}};
const X={ref:M+2,n:M+24,pu:W-M-62,q:W-M-34,v:W-M-2};
const head=()=>{doc.setFont('helvetica','bold');doc.setFontSize(8);doc.setTextColor(...mute);doc.text('RÉF.',X.ref,y+4);doc.text('PRODUIT',X.n,y+4);doc.text('PRIX UNIT.',X.pu,y+4,{align:'right'});doc.text('QTÉ',X.q,y+4,{align:'right'});doc.text('VALEUR',X.v,y+4,{align:'right'});y+=6};
doc.setFont('helvetica','bold');doc.setFontSize(20);doc.setTextColor(...ink);doc.text('Inventaire',M,y+7);
doc.setFont('helvetica','normal');doc.setFontSize(11);doc.setTextColor(...mute);doc.text('Inventaire du '+fmtD(document.getElementById('idate').value),W-M,y+7,{align:'right'});
y+=11;doc.setDrawColor(...acc);doc.setLineWidth(0.5);doc.line(M,y,W-M,y);y+=5;
let grand=0;
INV.forEach(o=>{const L=R.filter(r=>r.s===o.s);if(!L.length)return;need(24);
doc.setFillColor(239,230,216);doc.roundedRect(M,y,W-2*M,8,1.5,1.5,'F');doc.setFont('helvetica','bold');doc.setFontSize(12);doc.setTextColor(...acc);doc.text(o.s,M+3,y+5.6);y+=10;head();
let sub=0;doc.setFontSize(10);L.forEach(r=>{need(7);const qv=qty(r),v=qv*r.pu;sub+=v;doc.setFont('helvetica','normal');doc.setTextColor(...mute);doc.text(String(r.ref||''),X.ref,y+4.5);doc.setTextColor(...ink);doc.text(doc.splitTextToSize(String(r.n),X.pu-X.n-24)[0],X.n,y+4.5);doc.setTextColor(...mute);doc.text(pu(r.pu)+' €'+(r.u?' / '+r.u:''),X.pu,y+4.5,{align:'right'});doc.setTextColor(...ink);doc.setFont('helvetica','bold');doc.text(String(qv).replace('.',','),X.q,y+4.5,{align:'right'});doc.setFont('helvetica','normal');doc.text(r.pu?eur(v):'',X.v,y+4.5,{align:'right'});y+=6.5;doc.setDrawColor(...line);doc.setLineWidth(0.2);doc.line(M,y,W-M,y)});
grand+=sub;need(8);doc.setFont('helvetica','bold');doc.setTextColor(...ink);doc.text('Total '+o.s,X.n,y+5);doc.text(eur(sub),X.v,y+5,{align:'right'});y+=11});
need(12);doc.setDrawColor(...acc);doc.setLineWidth(0.5);doc.line(M,y,W-M,y);y+=7;doc.setFontSize(13);doc.setFont('helvetica','bold');doc.setTextColor(...acc);doc.text('Valeur totale du stock',M+2,y);doc.text(eur(grand),X.v,y,{align:'right'});
const n=doc.getNumberOfPages();for(let i=1;i<=n;i++){doc.setPage(i);doc.setFont('helvetica','normal');doc.setFontSize(8);doc.setTextColor(...mute);doc.text('Page '+i+' / '+n,W-M,297-8,{align:'right'})}
const name='Inventaire-'+(document.getElementById('idate').value||'')+'.pdf';
const ok=t=>{const el=document.getElementById('itot');el.innerHTML=t;setTimeout(calc,2500)};
if(window.Android&&window.Android.savePdf){window.Android.savePdf(doc.output('datauristring').split(',')[1],name);ok('PDF enregistré dans Téléchargements.')}
else if(dl){dl.save({filename:name,data:doc.output('blob')}).then(()=>ok('PDF téléchargé.'),()=>ok('Téléchargement annulé.'))}
else{doc.save(name);ok('PDF téléchargé.')}});
render();
}
