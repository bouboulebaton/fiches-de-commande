import json, sys
sys.path.insert(0, sys.argv[1])
from data import CATS

data = json.dumps(CATS, ensure_ascii=False)

html = r'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Outil Antiquaires</title>
<meta name="claude:search" content="Fiches de commande d'un restaurant, rangées par catégorie et par fournisseur : crèmerie, poissons, fruits et légumes, viandes et charcuteries, choucroute, économat. On saisit la quantité de chaque produit, puis un récapitulatif par fournisseur se remplit et peut être copié. Tons neutres crème et brun, bandeaux de couleur par catégorie, comme un bon de commande.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Marcellus&family=Montserrat:wght@400;500;600&display=swap" rel="stylesheet">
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
.big{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:18px}
.bt{display:flex;align-items:center;gap:18px;text-align:left;padding:26px 24px;min-height:140px;border-radius:22px;border:1px solid var(--line);background:var(--card);color:var(--ink);box-shadow:0 1px 2px rgba(60,40,20,.06),0 6px 20px rgba(60,40,20,.07);transition:transform .15s,box-shadow .15s}
.bt:hover{transform:translateY(-3px);box-shadow:0 3px 6px rgba(60,40,20,.08),0 14px 30px rgba(60,40,20,.12)}
.bt .ic{flex:none;width:76px;height:76px;border-radius:20px;display:grid;place-items:center;background:var(--tb);color:var(--tc)}
.bt .ic svg{width:40px;height:40px;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.bt b{display:block;font-size:24px;font-weight:600;margin-bottom:4px}
.bt small{font-size:14px;color:var(--mute)}
.tomenu{min-height:36px;padding:0 12px;font-size:14px;margin-top:20px}
</style>
<div id="menu"><div class="hero"><img src="__BRAND__" alt="Brasserie des Antiquaires"></div><h1>Outil de gestion</h1><p>Que veux-tu faire ?</p>
<div class="big">
<button class="bt" id="gocmd" style="--tb:#F6E9D3;--tc:#5C3A0A"><span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 3h6v3H9z"/><path d="M7 4.5H5.5A1.5 1.5 0 0 0 4 6v14a1.5 1.5 0 0 0 1.5 1.5h13A1.5 1.5 0 0 0 20 20V6a1.5 1.5 0 0 0-1.5-1.5H17"/><path d="M8 11h8M8 15h8M8 19h5"/></svg></span><span><b>Commandes</b><small>Fiches de commande par fournisseur ou par domaine</small></span></button>
<button class="bt" id="goinv" style="--tb:#E2EEFA;--tc:#0C447C"><span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 7l9-4 9 4v10l-9 4-9-4z"/><path d="M3 7l9 4 9-4M12 11v10"/><path d="M7.5 5l9 4"/></svg></span><span><b>Inventaire</b><small>Stock en chambre froide, congélateur et économat</small></span></button>
<button class="bt" id="gopre" style="--tb:#EDE3F5;--tc:#4B2A6E"><span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 9.5h17M8 3v4M16 3v4"/><path d="M8.5 14.5l2.2 2.2 4.8-4.7"/></svg></span><span><b>Précommandes</b><small>Commandes à l'avance, même fiche que les commandes</small></span></button>
<button class="bt" id="gorec" style="--tb:#E6F0D8;--tc:#27500A"><span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg></span><span><b>Récap de la semaine</b><small>Commandes et précommandes de la semaine, modifiables</small></span></button>
<button class="bt" id="gohist" style="--tb:#ECEAE5;--tc:#3F3D38"><span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12a9 9 0 1 0 3-6.7"/><path d="M3 4v4h4"/><path d="M12 7v5l3 2"/></svg></span><span><b>Historique</b><small>Toutes les commandes, précommandes et inventaires</small></span></button>
</div></div>
<div id="cmdwrap" hidden>
<button class="tomenu" data-menu>‹ Menu</button>
<header><h1 id="cmdh1">Fiches de commande</h1>
<div class="meta"><label for="date" id="datelbl">Commande du</label><input type="date" id="date"></div></header>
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
<button id="allbtn">Tout afficher</button> <button data-cadd>+ Ajouter un produit</button><br><button id="creset" hidden>Annuler toutes mes modifications de la liste</button></div>
<div id="bar" hidden><button id="back">← Accueil</button><h2 id="vt"></h2><button data-cadd style="margin-left:auto">+ Ajouter un produit</button></div>
<div id="cmenu" hidden role="menu"><button class="m" data-a="edit" role="menuitem">✎ Modifier</button><button class="m" data-a="move" role="menuitem">⇄ Déplacer</button><button class="m d" data-a="del" role="menuitem">🗑 Supprimer</button><span class="q">Supprimer ce produit ?</span><span class="yn"><button data-a="no">Non</button><button class="d" data-a="yes">Supprimer</button></span></div>
<form id="cform" hidden><div class="box"><h3></h3>
<label class="ed">Nom du produit<input name="p" autocomplete="off"></label>
<div class="two"><label>Domaine<select name="c"></select></label><label>Fournisseur<input name="s" list="csups" autocomplete="off"></label></div>
<div class="two"><label>Sous-catégorie (facultatif)<input name="g" list="cgroups" autocomplete="off"></label><label class="ed">Unité par défaut<select name="u"></select></label></div>
<div class="err"></div><div class="acts"><button type="button" id="ccancel">Annuler</button><button type="submit" style="background:var(--acc);color:var(--bg);border-color:var(--acc)">Enregistrer</button></div>
<datalist id="csups"></datalist><datalist id="cgroups"></datalist></div></form>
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
.r.a{grid-template-columns:minmax(0,1fr) 84px 116px auto!important;background:color-mix(in srgb,var(--gold2,#C69E21) 6%,transparent)}.r.a input.an{width:100%!important;min-width:0;text-align:left!important;padding:0 8px;font-size:15px}.r.a input.aq{width:64px!important}.r.a{grid-template-columns:64px minmax(0,1fr) auto!important;gap:6px!important}.r.a input.an{grid-column:1/-1}.r.a .addb{min-height:36px;padding:0 12px;border:1px solid var(--acc);background:var(--acc);color:var(--bg);border-radius:8px;font:inherit;font-size:13px;font-weight:600;cursor:pointer}.r.a .addb:hover{background:var(--gold2,#C69E21);border-color:var(--gold2,#C69E21);color:#2F2F2F}@media print{.r.a{display:none!important}}
.r{grid-template-columns:minmax(0,1fr) 84px 116px 30px}.r.x{grid-template-columns:minmax(0,1fr) 84px 116px 30px}
.r .dots{min-height:34px;width:30px;padding:0;border:0;background:transparent;font-size:20px;line-height:1;color:var(--mute);border-radius:8px}.r .dots:hover{background:var(--bg);color:var(--ink)}
@media print{.r .dots{display:none}}
#cmenu{position:fixed;z-index:20;background:var(--card);border:1px solid var(--line);border-radius:12px;box-shadow:0 8px 24px rgba(0,0,0,.14);padding:6px;display:flex;flex-direction:column;min-width:230px}
#cmenu[hidden]{display:none}#cmenu button{border:0;background:transparent;text-align:left;min-height:40px;padding:0 12px;border-radius:8px;font-size:15px}#cmenu button:hover{background:var(--bg)}
#cmenu .d{color:#B3261E}#cmenu .q{display:none;font-size:14px;padding:6px 12px 2px;color:var(--mute)}#cmenu .yn{display:none;gap:6px;padding:4px 6px}
#cmenu.ask .q,#cmenu.ask .yn{display:flex}#cmenu.ask .m{display:none}#cmenu .yn button{flex:1 1 auto;text-align:center;border:1px solid var(--line);padding:0 10px;white-space:nowrap}#cmenu .yn .d{background:#B3261E;color:#fff;border-color:#B3261E}
#cform{position:fixed;inset:0;z-index:30;background:rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center;padding:16px}#cform[hidden]{display:none}
#cform .box{background:var(--card);border-radius:16px;padding:20px;width:min(460px,100%);max-height:90vh;overflow:auto;display:grid;gap:12px}#cform h3{margin:0 0 4px;font-size:20px}
#cform label{display:grid;gap:4px;font-size:13px;color:var(--mute)}#cform input,#cform select{font:inherit;font-size:16px;min-height:44px;border:1px solid var(--line);border-radius:10px;padding:0 10px;background:var(--bg);color:var(--ink)}
#cform .two{display:grid;grid-template-columns:1fr 1fr;gap:12px}#cform.move .ed{display:none}#cform .acts{display:flex;gap:8px;justify-content:flex-end;margin-top:6px}#cform .err{color:#B3261E;font-size:14px}
#creset{margin:18px 0 0 8px;border:0;background:transparent;color:var(--mute);text-decoration:underline;font-size:14px}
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
<div id="fbar" hidden><div class="in"><span class="n" id="fn"></span><button id="fcopy">Copier</button><button class="main" id="fpdf" data-lbl>Exporter la feuille de commande</button></div></div>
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
<div class="acts"><button class="main" id="pdf" data-lbl>Exporter la feuille de commande</button><button id="copy">Copier la commande</button><button id="clear">Tout vider</button>
<span id="ask">Vider toutes les quantités ? <button id="yes">Oui, vider</button><button id="no">Annuler</button></span><span id="msg" aria-live="polite"></span></div>
</section>
</div>
<div id="wk" hidden>
<style>
#wk .top{padding:20px 0 6px;display:flex;flex-wrap:wrap;gap:12px 20px;align-items:end;justify-content:space-between}
#wk h1{font-size:clamp(30px,5vw,44px);line-height:1.05;margin:0;font-weight:600;letter-spacing:-.02em}
#wk .nav{display:flex;gap:8px;align-items:center;flex-wrap:wrap}#wk .nav b{font-size:16px;font-weight:600;min-width:220px;text-align:center}
#wk .note{color:var(--mute);font-size:14px;margin:4px 0 0}
#wk .card{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden;margin-top:18px}
#wk .card>h2{margin:0;padding:12px 16px;font-size:18px;font-weight:600;background:light-dark(#EFE6D8,#2E2A24);display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}
#wk .card>h2 small{font-weight:400;font-size:13px;color:var(--mute)}
#wk table{width:100%;border-collapse:collapse;font-size:15px}
#wk th{text-align:left;font-size:12px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--mute);padding:8px 12px;border-bottom:1px solid var(--line)}
#wk td{padding:5px 12px;border-top:1px solid var(--line);vertical-align:middle}
#wk td.n,#wk th.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap;width:120px}
#wk tr.sp td{background:light-dark(#FAF5EC,#26231F);font-size:13px;color:var(--mute);font-weight:600}
#wk .tag{display:inline-block;font-size:12px;font-weight:600;padding:2px 9px;border-radius:999px;margin-right:6px;min-width:100px;text-align:center}
#wk .tag.cmd{background:#F6E9D3;color:#5C3A0A}#wk .tag.pre{background:#EDE3F5;color:#4B2A6E}
#wk input.q{width:80px;height:36px;font:inherit;font-size:16px;text-align:center;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink)}
#wk input.u{width:90px;height:36px;font:inherit;font-size:15px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);padding:0 6px}
#wk .x{min-height:34px;width:34px;padding:0;border:0;background:transparent;color:var(--mute);font-size:18px}
#wk .x:hover{color:#B3261E}
#wk .del{min-height:34px;font-size:13px;padding:0 10px}
#wk .empty{padding:18px 16px;color:var(--mute)}
#wk .acts{display:flex;gap:10px;flex-wrap:wrap;margin-top:18px}
#wk .acts .main{background:var(--acc);color:var(--bg);border-color:var(--acc)}
#wkmsg{font-size:14px;color:var(--mute);align-self:center}
#wk .wklist{margin-top:18px;background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden}
#wk details.wkrow{border-top:1px solid var(--line)}#wk .wklist details.wkrow:first-child{border-top:0}
#wk details.wktot{margin-top:18px;background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden}
#wk summary{cursor:pointer;list-style:none;display:flex;align-items:center;gap:12px;padding:13px 16px;flex-wrap:wrap}#wk summary::-webkit-details-marker{display:none}
#wk summary:hover{background:var(--bg)}#wk summary::after{content:'›';margin-left:auto;font-size:20px;color:var(--mute);transition:transform .15s}#wk details[open]>summary::after{transform:rotate(90deg)}
#wk .wd{font-weight:600;min-width:170px}#wk .ws{font-weight:500}#wk .wn{color:var(--mute);font-size:14px}
#wk details[open]>summary{background:light-dark(#EFE6D8,#2E2A24)}#wk .wka{display:flex;justify-content:flex-end;padding:8px 12px;border-top:1px solid var(--line)}
@media (max-width:640px){#wk td,#wk th{padding:4px 6px}#wk td.n,#wk th.n{width:auto}#wk input.u{width:64px}#wk input.q{width:62px}}
</style>
<button class="tomenu" data-menu>‹ Menu</button>
<div class="top"><div><h1>Récap de la semaine</h1><p class="note">Chaque commande ou précommande exportée est enregistrée ici, une ligne par fournisseur. Touche une ligne pour voir et corriger le détail.</p></div>
<div class="nav"><button id="wkprev" aria-label="Semaine précédente">‹</button><b id="wklbl"></b><button id="wknext" aria-label="Semaine suivante">›</button><button id="wknow">Cette semaine</button></div></div>
<div id="wkbody"></div>
<div class="acts"><button class="main" id="wkpdf">Éditer le récap (PDF)</button><span id="wkmsg" aria-live="polite"></span></div>
</div>
<div id="hist" hidden>
<style>
#hist .top{padding:20px 0 6px}#hist h1{font-size:clamp(30px,5vw,44px);line-height:1.05;margin:0;font-weight:600;letter-spacing:-.02em}
#hist .tabs{display:flex;gap:8px;flex-wrap:wrap;margin:16px 0 4px;position:sticky;top:0;background:var(--bg);padding:8px 0;z-index:4}
#hist .tabs button[aria-selected=true]{background:var(--acc);color:var(--bg);border-color:var(--acc)}
#hist .tabs b{font-weight:500;opacity:.75;margin-left:6px}
#hist details{background:var(--card);border:1px solid var(--line);border-radius:14px;margin-top:12px;overflow:hidden}
#hist summary{cursor:pointer;list-style:none;padding:14px 16px;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
#hist summary::-webkit-details-marker{display:none}
#hist summary .d{font-weight:600;font-size:16px}#hist summary .s{color:var(--mute);font-size:14px;flex:1}
#hist summary::after{content:'›';font-size:20px;color:var(--mute);transition:transform .15s}#hist details[open] summary::after{transform:rotate(90deg)}
#hist table{width:100%;border-collapse:collapse;font-size:15px}
#hist td,#hist th{padding:5px 14px;border-top:1px solid var(--line);text-align:left}
#hist th{font-size:12px;text-transform:uppercase;letter-spacing:.04em;color:var(--mute);font-weight:600}
#hist td.n,#hist th.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
#hist tr.sp td{background:light-dark(#FAF5EC,#26231F);font-size:13px;color:var(--mute);font-weight:600}
#hist tfoot td{font-weight:600;border-top:2px solid var(--line)}
#hist .ha{display:flex;gap:8px;justify-content:flex-end;padding:10px 14px;border-top:1px solid var(--line)}
#hist .empty{padding:18px 0;color:var(--mute)}
</style>
<button class="tomenu" data-menu>‹ Menu</button>
<div class="top"><h1>Historique</h1></div>
<div class="tabs" role="tablist"><button role="tab" data-h="cmd">Commandes<b></b></button><button role="tab" data-h="pre">Précommandes<b></b></button><button role="tab" data-h="inv">Inventaires<b></b></button></div>
<div id="hbody"></div>
</div>
__INVHTML__
</main>
<style id="theme">
:root{--bg:light-dark(#FFF7E8,#1E1D1C);--card:light-dark(#FFFFFF,#2A2826);--ink:light-dark(#2F2F2F,#EFE7D6);--mute:light-dark(#7B7366,#B3AA98);--line:light-dark(#EADFC6,#3D3A35);--acc:light-dark(#2F2F2F,#D4AC3A);--gold:light-dark(#B48C14,#D4AC3A);--gold2:#C69E21;--serif:Marcellus,'Cormorant Garamond',Georgia,serif}
body{font-family:Montserrat,system-ui,sans-serif;font-size:15.5px;background:var(--bg)}
h1,#menu h1,#inv h1,#wk h1,#hist h1{font-family:var(--serif);font-weight:400;letter-spacing:.01em}
h2,.cat h2,#bar h2,.ibar2 h2,#recap h2,h3{font-family:var(--serif);font-weight:400;letter-spacing:.01em}
button{border-radius:4px;font-family:inherit}
button:hover{border-color:var(--gold2)}
.main,#fbar .main,#ibar .main,.acts .main,#wk .acts .main,#syncdlg .main,#iform [type=submit],#cform [type=submit]{background:var(--acc)!important;color:var(--bg)!important;border-color:var(--acc)!important;text-transform:uppercase;letter-spacing:.08em;font-size:13px;font-weight:600}
.main:hover,#iform [type=submit]:hover,#cform [type=submit]:hover{background:var(--gold2)!important;border-color:var(--gold2)!important;color:#2F2F2F!important}
#menu{padding:0 0 28px}
#menu .hero{margin:0 -16px 26px;padding:34px 16px 30px;background:#2F2F2F;display:flex;justify-content:center;border-bottom:3px solid var(--gold2);
background-image:repeating-linear-gradient(135deg,transparent 0 22px,rgba(198,158,33,.10) 22px 23px),repeating-linear-gradient(45deg,transparent 0 22px,rgba(198,158,33,.10) 22px 23px)}
#menu .hero img{width:min(260px,60vw);height:auto;display:block}
#menu h1{text-align:center;font-size:clamp(28px,4.5vw,40px);margin:0 0 4px}
#menu>p{text-align:center;text-transform:uppercase;letter-spacing:.18em;font-size:12px;color:var(--gold);margin:0 0 28px}
#menu>p::before,#menu>p::after{content:'';display:inline-block;width:38px;height:1px;background:var(--gold2);vertical-align:middle;margin:0 12px}
.bt{border-radius:6px;border:1px solid var(--line);box-shadow:none;background:var(--card);position:relative;min-height:120px}
.bt::after{content:'';position:absolute;inset:6px;border:1px solid transparent;border-radius:3px;pointer-events:none;transition:border-color .2s}
.bt:hover{transform:none;box-shadow:0 10px 26px rgba(47,47,47,.10)}.bt:hover::after{border-color:var(--gold2)}
.bt .ic{border-radius:50%;width:68px;height:68px;background:transparent!important;color:var(--gold)!important;border:1px solid var(--gold2)}
.bt .ic svg{stroke-width:1.3;width:34px;height:34px}
.bt b{font-family:var(--serif);font-weight:400;font-size:25px;letter-spacing:.01em}
.bt small{font-size:13px}
#syncbtn{margin:24px auto 0;border-radius:999px;font-size:13px}
.tomenu{border-radius:999px;text-transform:uppercase;letter-spacing:.1em;font-size:11.5px;font-weight:600}
header h1,#inv .top h1{position:relative;padding-bottom:10px}
header h1::after,#inv .top h1::after,#wk h1::after,#hist h1::after{content:'';display:block;width:56px;height:2px;background:var(--gold2);margin-top:10px}
#home h2,.ih2{color:var(--gold);letter-spacing:.16em;font-family:Montserrat,sans-serif;font-weight:600}
.tile{border-radius:6px;box-shadow:none}.tile:hover{transform:none;border-color:var(--gold2);box-shadow:0 8px 20px rgba(47,47,47,.08)}
.tile .nm{font-family:var(--serif);font-weight:400;font-size:19px}
.tile .bd{background:var(--gold2);color:#2F2F2F;border-radius:3px;text-transform:uppercase;letter-spacing:.06em;font-size:10.5px}
.cat,.icard,#recap,#wk .card,#wk .wklist,#wk details.wktot,#hist details{border-radius:6px}
.icard .ih,#wk .card>h2{font-family:var(--serif);font-weight:400;font-size:19px;background:light-dark(#F6EBD3,#34302B);border-bottom:1px solid var(--gold2)}
nav a{border-radius:3px}
#fbar,#ibar{border-top:2px solid var(--gold2)}
.r.on,.itab tr.on{background:light-dark(#FDF3DC,#332E26)}
.r input,.r select,.itab input,#isearch,.meta input{border-radius:3px}
.r input:focus,.itab input:focus{border-color:var(--gold2);outline:none;box-shadow:0 0 0 2px rgba(198,158,33,.25)}
#hist .tabs button[aria-selected=true]{background:var(--acc);color:var(--bg)}
#wk summary .wd{font-family:var(--serif);font-weight:400;font-size:17px}
.r,.r.x{grid-template-columns:minmax(0,1fr) 70px 100px 26px;gap:8px}.r input{width:70px}.r .dots{width:26px}
#netbar.off{background:#2F2F2F;color:#F3D98A}#netbar.back{background:#E9DDBA;color:#2F2F2F}
</style>
<script>__JSPDF__</script>
<script>__INVJS__</script>
<script>
{
const CAT0=__DATA__;let CATS=CAT0;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const KINDK={cmd:'fiches-commande-v1',pre:'precommandes-v1'};let KIND='cmd';let KEY=KINDK.cmd;
const RKEY='recap-v1';const KW={cmd:{h1:'Fiches de commande',lbl:'Commande du',btn:'Exporter la feuille de commande',pdf:'Feuille de commande',file:'Commande',txt:'Commande'},pre:{h1:'Précommandes',lbl:'Précommande du',btn:'Exporter la précommande',pdf:'Feuille de précommande',file:'Precommande',txt:'Précommande'}};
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

const addRow=(c,s,g)=>`<div class="r a" data-ac="${esc(c.id)}" data-as="${esc(s.name)}" data-ag="${esc(g)}"><input class="an" type="text" placeholder="Nouveau produit${g?' ('+esc(g)+')':''}" aria-label="Nouveau produit"><input class="aq" type="number" inputmode="decimal" min="0" step="0.5" aria-label="Quantité nouveau produit"><select class="u au" aria-label="Unité nouveau produit">${opts('')}</select><button type="button" class="addb">Ajouter</button></div>`;
const free=(c,s)=>[0,1].map(n=>`<div class="r x" data-x="${pid(c,s,'libre-'+n)}"><input class="xn" type="text" placeholder="Autre produit" aria-label="Produit libre"><input class="xq" type="number" inputmode="decimal" min="0" step="0.5" aria-label="Quantité produit libre"><select class="u xu" aria-label="Unité produit libre">${opts('')}</select><span></span></div>`).join('');
const CEK='commandes-edits-v1';let ced={del:{},mod:{},add:[]};
const loadCed=()=>{let o={};try{o=JSON.parse(localStorage.getItem(CEK)||'{}')||{}}catch(e){}ced={del:o.del||{},mod:o.mod||{},add:Array.isArray(o.add)?o.add:[]}};const saveCed=()=>{try{localStorage.setItem(CEK,JSON.stringify(ced))}catch(e){}};
const rebuildC=()=>{loadCed();const all=[];CAT0.forEach(c=>c.sups.forEach(s=>s.groups.forEach(([g,it])=>it.forEach(([p,u])=>{const k=pid(c,s,p);if(ced.del[k])return;const m=ced.mod[k]||{};all.push({c:m.c||c.id,s:m.s||s.name,g:m.g!==undefined?m.g:g,p:m.p||p,u:m.u!==undefined?m.u:u,k})}))));ced.add.forEach(x=>{if(CAT0.some(c=>c.id===x.c))all.push(Object.assign({},x))});
CATS=CAT0.map(c=>{const sn=c.sups.map(s=>s.name);all.forEach(x=>{if(x.c===c.id&&!sn.includes(x.s))sn.push(x.s)});
const sups=sn.map(name=>{const os=c.sups.find(s=>s.name===name);const gn=os?os.groups.map(g=>g[0]):[];all.forEach(x=>{if(x.c===c.id&&x.s===name&&!gn.includes(x.g))gn.push(x.g)});
const groups=gn.map(g=>[g,all.filter(x=>x.c===c.id&&x.s===name&&x.g===g).map(x=>[x.p,x.u,x.k])]).filter(g=>g[1].length);return {name,groups}}).filter(s=>s.groups.length);
return Object.assign({},c,{sups})}).filter(c=>c.sups.length)};
rebuildC();
const grid=document.getElementById('grid');
const renderGrid=()=>{document.getElementById('nav').innerHTML=CATS.map(c=>`<a href="#${c.id}">${esc(c.name)}<b>${count(c)}</b></a>`).join('');
grid.innerHTML=CATS.map(c=>`<section id="${c.id}" class="cat"><h2>${esc(c.name)}</h2>${c.sups.map(s=>`<div class="sup" data-s="${esc(s.name)}"><div class="sh" data-bg="${c.bg}" data-ink="${c.ink}" data-dbg="${c.dbg}" data-dink="${c.dink}">${esc(s.name)}<span>${s.groups.reduce((b,g)=>b+g[1].length,0)} produits</span></div><div class="items">${s.groups.map(g=>(g[0]?`<div class="sub">${esc(g[0])}</div>`:'')+g[1].map(([p,u,K])=>{const id=K||pid(c,s,p);return `<label class="r" for="${id}"><span>${esc(p)}</span><input id="${id}" type="number" inputmode="decimal" min="0" step="0.5" aria-label="Quantité ${esc(p)}"><select class="u" data-p="${id}" data-d="${esc(defU(u))}" aria-label="Unité ${esc(p)}">${opts(u)}</select><button type="button" class="dots" data-cm="${id}" aria-label="Options ${esc(p)}">⋮</button></label>`}).join('')+addRow(c,s,g[0])).join('')}</div></div>`).join('')}</section>`).join('');
paint()};
const doAdd=r=>{const n=r.querySelector('.an');const p=n.value.trim();if(!p){n.focus();return}const q=r.querySelector('.aq').value,u=r.querySelector('.au').value;loadCed();const k='cadd-'+Date.now().toString(36)+Math.random().toString(36).slice(2,5);
ced.add.push({c:r.dataset.ac,s:r.dataset.as,g:r.dataset.ag,p,u,k});saveCed();if(q&&+q>0)st.q[k]=q;if(u)st.u[k]=u;save();const sel=`.r.a[data-ac="${CSS.escape(r.dataset.ac)}"][data-as="${CSS.escape(r.dataset.as)}"][data-ag="${CSS.escape(r.dataset.ag)}"] .an`;afterC();if(typeof snap==='function')snap();const nr=document.querySelector(sel);if(nr)nr.focus()};
grid.addEventListener('click',e=>{const b=e.target.closest('.addb');if(b)doAdd(b.closest('.r.a'))});
grid.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.closest('.r.a')){e.preventDefault();doAdd(e.target.closest('.r.a'))}});
const migX=()=>{let ch=0;loadCed();CATS.forEach(c=>c.sups.forEach(s=>[0,1].forEach(n=>{const x=pid(c,s,'libre-'+n);const o=st.x[x];if(!o)return;if(o.n){const k='cadd-'+Date.now().toString(36)+n+Math.random().toString(36).slice(2,5);const g=s.groups.length?s.groups[s.groups.length-1][0]:'';ced.add.push({c:c.id,s:s.name,g,p:o.n,u:o.u||'',k});if(o.q&&+o.q>0)st.q[k]=o.q;if(o.u)st.u[k]=o.u;ch=1}delete st.x[x]})));if(ch){saveCed();save();rebuildC();renderGrid()}};
const paint=()=>{const d=isDark();document.querySelectorAll('.sh').forEach(h=>{h.style.background=d?h.dataset.dbg:h.dataset.bg;h.style.color=d?h.dataset.dink:h.dataset.ink})};
renderGrid();matchMedia('(prefers-color-scheme: dark)').addEventListener('change',paint);
new MutationObserver(paint).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});
const dateEl=document.getElementById('date');
const today=()=>{const n=new Date();return n.getFullYear()+'-'+String(n.getMonth()+1).padStart(2,'0')+'-'+String(n.getDate()).padStart(2,'0')};
const fmtDate=s=>{if(!s)return '';const [y,m,d]=s.split('-');return d+'/'+m+'/'+y};
const inView=(c,s)=>!view||(view.t==='sup'?s.name===view.v:view.t==='cat'?c.id===view.v:true);
const lines=()=>{const out=[];CATS.forEach(c=>c.sups.forEach(s=>{const it=[];s.groups.forEach(g=>g[1].forEach(([p,u,K])=>{const k=K||pid(c,s,p);const v=st.q[k];if(v&&+v>0)it.push([p,v,st.u[k]??defU(u)])}));[0,1].forEach(n=>{const o=st.x[pid(c,s,'libre-'+n)];if(o&&o.n&&o.q&&+o.q>0)it.push([o.n,o.q,o.u||''])});if(it.length)out.push({t:s.name+' · '+c.name,it})}));return out};
const recap=()=>{const L=lines();const n=L.reduce((a,x)=>a+x.it.length,0);const fn=document.getElementById('fn');if(fn)fn.innerHTML=n?`<b>${n}</b> produit${n>1?'s':''} à commander`:'Aucune quantité saisie';
document.getElementById('count').textContent=n?n+' produit'+(n>1?'s':'')+' à commander, '+L.length+' fiche'+(L.length>1?'s':'')+' fournisseur.':"Aucune quantité saisie pour l'instant.";
document.getElementById('rs').innerHTML=L.map(x=>`<div><h3>${esc(x.t)}</h3><ul>${x.it.map(([p,v,u])=>`<li>${esc(p)} : ${esc(v)}${u?' '+esc(u):''}</li>`).join('')}</ul></div>`).join('')};
const apply=()=>{dateEl.value=st.date||today();document.querySelectorAll('.r.x').forEach(r=>{const o=st.x[r.dataset.x]||{};r.querySelector('.xn').value=o.n||'';r.querySelector('.xq').value=o.q||'';r.querySelector('.xu').value=o.u||'';r.classList.toggle('on',!!(o.n&&o.q&&+o.q>0))});document.querySelectorAll('.r:not(.x):not(.a) input').forEach(i=>{const v=st.q[i.id];i.value=v??'';i.closest('.r').classList.toggle('on',!!(v&&+v>0))});document.querySelectorAll('.r:not(.x):not(.a) select').forEach(s=>{s.value=st.u[s.dataset.p]??s.dataset.d});recap()};
const snap=()=>window.claude?.hot?.snapshot?.(()=>st);
const setX=r=>{const o={n:r.querySelector('.xn').value.trim(),q:r.querySelector('.xq').value,u:r.querySelector('.xu').value};if(!o.n&&!o.q&&!o.u)delete st.x[r.dataset.x];else st.x[r.dataset.x]=o;r.classList.toggle('on',!!(o.n&&o.q&&+o.q>0));save();recap();snap()};
grid.addEventListener('input',e=>{const r=e.target.closest('.r.x');if(r)setX(r)});
grid.addEventListener('change',e=>{const s=e.target;if(s.closest('.r.a'))return;if(s.closest('.r.x')){setX(s.closest('.r.x'));return}if(!s.matches('select'))return;if(s.value===s.dataset.d)delete st.u[s.dataset.p];else st.u[s.dataset.p]=s.value;save();recap();snap()});
grid.addEventListener('input',e=>{const i=e.target;if(!i.matches('input')||i.closest('.r.x')||i.closest('.r.a'))return;if(i.value==='')delete st.q[i.id];else st.q[i.id]=i.value;i.closest('.r').classList.toggle('on',+i.value>0);save();recap();snap()});
dateEl.addEventListener('input',()=>{st.date=dateEl.value;save();snap()});
const msg=t=>{const m=document.getElementById('msg');m.textContent=t;setTimeout(()=>{if(m.textContent===t)m.textContent=''},2500)};
document.getElementById('copy').addEventListener('click',async()=>{const L=lines();if(!L.length){msg('Saisis au moins une quantité.');return}
const txt=KW[KIND].txt+' du '+fmtDate(dateEl.value)+'\n\n'+L.map(x=>x.t+'\n'+x.it.map(([p,v,u])=>'- '+p+' : '+v+(u?' '+u:'')).join('\n')).join('\n\n');
try{await navigator.clipboard.writeText(txt);msg('Commande copiée.')}catch(e){const t=document.createElement('textarea');t.value=txt;t.style.position='fixed';t.style.opacity='0';document.body.appendChild(t);t.select();const ok=document.execCommand('copy');t.remove();msg(ok?'Commande copiée.':'Copie impossible ici.')}});
let dl=null;try{window.claude?.use?.('downloads')?.then(d=>{dl=d},()=>{})}catch(e){}
document.getElementById('pdf').addEventListener('click',()=>{const L=lines();if(!L.length){msg('Saisis au moins une quantité.');return}
if(!window.jspdf){msg('Export PDF indisponible.');return}
const doc=new window.jspdf.jsPDF({unit:'mm',format:'a4'});const W=210,M=15;let y=M;
const ink=[43,38,34],mute=[122,112,102],acc=[74,47,28],line=[217,207,194];
const need=h=>{if(y+h>297-M){doc.addPage();y=M}};
doc.setFont('helvetica','bold');doc.setFontSize(20);doc.setTextColor(...ink);doc.text(KW[KIND].pdf,M,y+7);
doc.setFont('helvetica','normal');doc.setFontSize(11);doc.setTextColor(...mute);doc.text(KW[KIND].txt+' du '+fmtDate(dateEl.value),W-M,y+7,{align:'right'});
y+=11;doc.setDrawColor(...acc);doc.setLineWidth(0.5);doc.line(M,y,W-M,y);y+=6;
L.forEach(x=>{need(18);doc.setFillColor(246,233,211);doc.roundedRect(M,y,W-2*M,8,1.5,1.5,'F');doc.setFont('helvetica','bold');doc.setFontSize(12);doc.setTextColor(...acc);doc.text(x.t,M+3,y+5.6);
doc.setFont('helvetica','normal');doc.setFontSize(9);doc.text(x.it.length+' produit'+(x.it.length>1?'s':''),W-M-3,y+5.6,{align:'right'});y+=10;
doc.setFontSize(11);x.it.forEach(([p,v,u])=>{need(7.5);doc.setTextColor(...ink);doc.text(String(p),M+3,y+5);doc.setFont('helvetica','bold');doc.text(String(v),W-M-32,y+5,{align:'right'});doc.setFont('helvetica','normal');doc.setTextColor(...mute);doc.text(u?String(u):'',W-M-28,y+5);y+=7.5;doc.setDrawColor(...line);doc.setLineWidth(0.2);doc.line(M,y,W-M,y)});y+=6});
const n=doc.getNumberOfPages();for(let i=1;i<=n;i++){doc.setPage(i);doc.setFontSize(8);doc.setTextColor(...mute);doc.text('Page '+i+' / '+n,W-M,297-8,{align:'right'})}
const name=KW[KIND].file+'-'+(dateEl.value||today())+'.pdf';record(L);
const reset=()=>{CATS.forEach(c=>c.sups.forEach(s=>{s.groups.forEach(g=>g[1].forEach(([p,u,K])=>{delete st.q[K||pid(c,s,p)]}));[0,1].forEach(n=>{const k=pid(c,s,'libre-'+n);const o=st.x[k];if(o){if(o.u)st.x[k]={n:'',q:'',u:o.u};else delete st.x[k]}})}));save();apply();snap()};
if(window.Android&&window.Android.savePdf){window.Android.savePdf(doc.output('datauristring').split(',')[1],name);reset();msg('PDF enregistré, quantités remises à zéro.')}
else if(dl){dl.save({filename:name,data:doc.output('blob')}).then(()=>{reset();msg('PDF téléchargé, quantités remises à zéro.')},()=>msg('Téléchargement annulé.'))}
else{doc.save(name);reset();msg('PDF téléchargé, quantités remises à zéro.')}});
let SUPS=[];const mkSups=()=>{SUPS=[];CATS.forEach(c=>c.sups.forEach(s=>{let o=SUPS.find(x=>x.n===s.name);if(!o){o={n:s.name,cats:[],bg:c.bg,ink:c.ink};SUPS.push(o)}o.cats.push(c)}))};mkSups();
const filled=(c,s)=>{let n=0;s.groups.forEach(g=>g[1].forEach(([p,u,K])=>{const v=st.q[K||pid(c,s,p)];if(v&&+v>0)n++}));[0,1].forEach(i=>{const o=st.x[pid(c,s,'libre-'+i)];if(o&&o.n&&o.q&&+o.q>0)n++});return n};
const ICONS={menager:'<path d="M9 3h6v3H9z"/><path d="M10 6l-2 4v10a1 1 0 0 0 1 1h6a1 1 0 0 0 1-1V10l-2-4"/><path d="M8 13h8"/><path d="M17 4l3-1M17 6.5h3"/>',cremerie:'<path d="M9 2h6v3l2 3v12a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2V8l2-3z"/><path d="M7 12h10"/>',poissons:'<path d="M2 12c3-5 9-6 14-3l5-3v12l-5-3c-5 3-11 2-14-3z"/><circle cx="7" cy="11" r=".6"/>','fruits-legumes':'<path d="M5 19l9-9a3 3 0 0 1 4 4l-9 9-4-4z"/><path d="M16 8l3-3M15 5l1 3M19 9l-3-1"/>',viandes:'<path d="M15 4a5 5 0 0 1 5 5c0 4-6 6-9 9l-3 1-2-2 1-3c3-3 5-9 8-10z"/><path d="M6 18l-3 3"/>',choucroute:'<path d="M7 3h10v3H7z"/><path d="M6 6h12v13a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2z"/><path d="M9 12h6M9 15h6"/>',economat:'<path d="M3 7l9-4 9 4v10l-9 4-9-4z"/><path d="M3 7l9 4 9-4M12 11v10"/>'};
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
document.querySelector('#recap h2').textContent='Récapitulatif de toute la '+(KIND==='pre'?'précommande':'commande');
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
const loadSt=()=>{let o={};try{o=JSON.parse(localStorage.getItem(KEY)||'{}')||{}}catch(e){}st=Object.assign({q:{},u:{},x:{},date:''},o);if(!st.q)st.q={};if(!st.u)st.u={};if(!st.x)st.x={}};
const setKind=k=>{KIND=k;KEY=KINDK[k];loadSt();migX();const w=KW[k];document.getElementById('cmdh1').textContent=w.h1;document.getElementById('datelbl').textContent=w.lbl;document.querySelectorAll('[data-lbl]').forEach(b=>b.textContent=w.btn);document.getElementById('cmdwrap').dataset.kind=k;apply()};
const rd=()=>{let o={};try{o=JSON.parse(localStorage.getItem(RKEY)||'{}')||{}}catch(e){}if(!o.o||typeof o.o!=='object')o.o={};return o};
const wr=o=>{try{localStorage.setItem(RKEY,JSON.stringify(o))}catch(e){}};
const record=L=>{const o=rd();const id=KIND+'-'+Date.now().toString(36)+Math.random().toString(36).slice(2,6);o.o[id]={k:KIND,d:dateEl.value||today(),at:Date.now(),L:L.map(x=>({t:x.t,it:x.it.map(a=>[String(a[0]),String(a[1]),String(a[2]||'')])}))};wr(o)};
const pd=s=>{const [y,m,d]=s.split('-').map(Number);return new Date(y,m-1,d)};const ymd=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const monday=d=>{const x=new Date(d.getFullYear(),d.getMonth(),d.getDate());x.setDate(x.getDate()-((x.getDay()+6)%7));return x};
let wk=monday(new Date());
const JOURS=['dimanche','lundi','mardi','mercredi','jeudi','vendredi','samedi'];const MOIS=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'];
const wkLabel=()=>{const e=new Date(wk);e.setDate(e.getDate()+6);return 'Semaine du '+wk.getDate()+(wk.getMonth()!==e.getMonth()?' '+MOIS[wk.getMonth()]:'')+(wk.getFullYear()!==e.getFullYear()?' '+wk.getFullYear():'')+' au '+e.getDate()+' '+MOIS[e.getMonth()]+' '+e.getFullYear()};
const wkEntries=()=>{const a=ymd(wk),e=new Date(wk);e.setDate(e.getDate()+6);const b=ymd(e);const o=rd();return Object.entries(o.o).filter(([id,x])=>x&&x.d>=a&&x.d<=b).sort((p,q)=>p[1].d<q[1].d?-1:p[1].d>q[1].d?1:p[1].at-q[1].at)};
const numv=v=>{const n=parseFloat(String(v).replace(',','.'));return isFinite(n)?n:0};
const fmtN=n=>String(Math.round(n*1000)/1000).replace('.',',');
const aggregate=E=>{const sup={};E.forEach(([id,x])=>x.L.forEach(g=>{const s=sup[g.t]||(sup[g.t]={});g.it.forEach(([p,v,u])=>{const k=p+'|'+u;const r=s[k]||(s[k]={p,u,cmd:0,pre:0});r[x.k==='pre'?'pre':'cmd']+=numv(v)})}));return sup};
const dayLbl=d=>{const x=pd(d);return JOURS[x.getDay()].replace(/^./,c=>c.toUpperCase())+' '+x.getDate()+' '+MOIS[x.getMonth()]};
const wkOpen=new Set();
const supOf=t=>t.split(' · ')[0];
const renderWk=()=>{document.getElementById('wklbl').textContent=wkLabel();const E=wkEntries();const body=document.getElementById('wkbody');
if(!E.length){body.innerHTML='<div class="card"><div class="empty">Aucune commande ni précommande enregistrée cette semaine.</div></div>';return}
let h='<div class="wklist">';
E.forEach(([id,x])=>{const sups=[...new Set(x.L.map(g=>supOf(g.t)))];sups.forEach(sp=>{const key=id+'|'+sp;const gs=x.L.map((g,gi)=>[g,gi]).filter(([g])=>supOf(g.t)===sp);const n=gs.reduce((a,[g])=>a+g.it.length,0);
h+='<details class="wkrow" data-key="'+esc(key)+'"'+(wkOpen.has(key)?' open':'')+'><summary><span class="tag '+(x.k==='pre'?'pre':'cmd')+'">'+(x.k==='pre'?'Précommande':'Commande')+'</span><span class="wd">'+dayLbl(x.d)+'</span><span class="ws">'+esc(sp)+'</span><span class="wn">'+n+' produit'+(n>1?'s':'')+'</span></summary><table><thead><tr><th>Produit</th><th class="n">Quantité</th><th>Unité</th><th></th></tr></thead><tbody>';
gs.forEach(([g,gi])=>{if(gs.length>1||g.t.includes(' · '))h+='<tr class="sp"><td colspan="4">'+esc(g.t.split(' · ').slice(1).join(' · ')||g.t)+'</td></tr>';g.it.forEach((a,ii)=>{h+='<tr><td>'+esc(a[0])+'</td><td class="n"><input class="q" inputmode="decimal" value="'+esc(a[1])+'" data-e="'+id+'|'+gi+'|'+ii+'|1" aria-label="Quantité '+esc(a[0])+'"></td><td><input class="u" value="'+esc(a[2])+'" data-e="'+id+'|'+gi+'|'+ii+'|2" aria-label="Unité '+esc(a[0])+'"></td><td><button class="x" data-rm="'+id+'|'+gi+'|'+ii+'" aria-label="Retirer '+esc(a[0])+'">×</button></td></tr>'})});
h+='</tbody></table><div class="wka"><button class="del" data-del="'+id+'" data-sup="'+esc(sp)+'">Supprimer cette commande '+esc(sp)+'</button></div></details>'})});
h+='</div>';
const A=aggregate(E);h+='<details class="wkrow wktot"'+(wkOpen.has('__tot')?' open':'')+' data-key="__tot"><summary><span class="wd">Total de la semaine</span><span class="ws">'+E.filter(e=>e[1].k!=='pre').length+' commande(s) · '+E.filter(e=>e[1].k==='pre').length+' précommande(s)</span></summary><table><thead><tr><th>Produit</th><th class="n">Commandé</th><th class="n">Précommandé</th></tr></thead><tbody>';
Object.keys(A).forEach(t=>{h+='<tr class="sp"><td colspan="3">'+esc(t)+'</td></tr>';Object.values(A[t]).sort((a,b)=>a.p.localeCompare(b.p,'fr')).forEach(r=>{h+='<tr><td>'+esc(r.p)+'</td><td class="n">'+(r.cmd?fmtN(r.cmd)+' '+esc(r.u):'')+'</td><td class="n">'+(r.pre?fmtN(r.pre)+' '+esc(r.u):'')+'</td></tr>'})});h+='</tbody></table></details>';
body.innerHTML=h;body.querySelectorAll('details.wkrow').forEach(d=>d.addEventListener('toggle',()=>{if(d.open)wkOpen.add(d.dataset.key);else wkOpen.delete(d.dataset.key)}))};
const wkb=document.getElementById('wkbody');
wkb.addEventListener('change',e=>{const i=e.target;if(!i.dataset.e)return;const [id,gi,ii,f]=i.dataset.e.split('|');const o=rd();const x=o.o[id];if(!x)return;x.L[+gi].it[+ii][+f]=i.value.trim();wr(o);renderWk()});
wkb.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const o=rd();
if(b.dataset.rm){const [id,gi,ii]=b.dataset.rm.split('|');const x=o.o[id];if(!x)return;x.L[+gi].it.splice(+ii,1);if(!x.L[+gi].it.length)x.L.splice(+gi,1);if(!x.L.length)delete o.o[id];wr(o);renderWk()}
else if(b.dataset.del){if(b.dataset.c){const x=o.o[b.dataset.del];if(x){x.L=x.L.filter(g=>supOf(g.t)!==b.dataset.sup);if(!x.L.length)delete o.o[b.dataset.del]}wr(o);renderWk()}else{b.dataset.c=1;const old=b.textContent;b.textContent='Confirmer la suppression';setTimeout(()=>{if(b.isConnected){delete b.dataset.c;b.textContent=old}},4000)}}});
document.getElementById('wkprev').addEventListener('click',()=>{wk.setDate(wk.getDate()-7);renderWk()});
document.getElementById('wknext').addEventListener('click',()=>{wk.setDate(wk.getDate()+7);renderWk()});
document.getElementById('wknow').addEventListener('click',()=>{wk=monday(new Date());renderWk()});
const wkmsg=t=>{const m=document.getElementById('wkmsg');m.textContent=t;setTimeout(()=>{if(m.textContent===t)m.textContent=''},2500)};
document.getElementById('wkpdf').addEventListener('click',()=>{const E=wkEntries();if(!E.length){wkmsg('Rien à éditer pour cette semaine.');return}if(!window.jspdf){wkmsg('Export PDF indisponible.');return}
const doc=new window.jspdf.jsPDF({unit:'mm',format:'a4'});const W=210,M=15;let y=M;const ink=[43,38,34],mute=[122,112,102],acc=[74,47,28],line=[217,207,194];
const need=h=>{if(y+h>297-M-6){doc.addPage();y=M}};
doc.setFont('helvetica','bold');doc.setFontSize(20);doc.setTextColor(...ink);doc.text('Récap de la semaine',M,y+7);doc.setFont('helvetica','normal');doc.setFontSize(11);doc.setTextColor(...mute);doc.text(wkLabel(),W-M,y+7,{align:'right'});
y+=11;doc.setDrawColor(...acc);doc.setLineWidth(0.5);doc.line(M,y,W-M,y);y+=7;
doc.setFont('helvetica','bold');doc.setFontSize(14);doc.setTextColor(...acc);doc.text('Total de la semaine',M,y);y+=4;
const A=aggregate(E);const cx1=W-M-40,cx2=W-M-2;
const hdr=()=>{doc.setFont('helvetica','bold');doc.setFontSize(8);doc.setTextColor(...mute);doc.text('PRODUIT',M+2,y+4);doc.text('COMMANDÉ',cx1,y+4,{align:'right'});doc.text('PRÉCOMMANDÉ',cx2,y+4,{align:'right'});y+=6};
Object.keys(A).forEach(t=>{need(22);doc.setFillColor(239,230,216);doc.roundedRect(M,y,W-2*M,7,1.5,1.5,'F');doc.setFont('helvetica','bold');doc.setFontSize(11);doc.setTextColor(...acc);doc.text(t,M+3,y+5);y+=9;hdr();
doc.setFontSize(10);Object.values(A[t]).sort((a,b)=>a.p.localeCompare(b.p,'fr')).forEach(r=>{need(7);doc.setFont('helvetica','normal');doc.setTextColor(...ink);doc.text(doc.splitTextToSize(r.p,cx1-M-40)[0],M+2,y+4.5);doc.setFont('helvetica','bold');doc.text(r.cmd?fmtN(r.cmd)+' '+r.u:'',cx1,y+4.5,{align:'right'});doc.text(r.pre?fmtN(r.pre)+' '+r.u:'',cx2,y+4.5,{align:'right'});y+=6.5;doc.setDrawColor(...line);doc.setLineWidth(0.2);doc.line(M,y,W-M,y)});y+=5});
need(16);y+=3;doc.setFont('helvetica','bold');doc.setFontSize(14);doc.setTextColor(...acc);doc.text('Détail',M,y);y+=6;
E.forEach(([id,x])=>{need(20);doc.setFillColor(...(x.k==='pre'?[237,227,245]:[246,233,211]));doc.roundedRect(M,y,W-2*M,8,1.5,1.5,'F');doc.setFont('helvetica','bold');doc.setFontSize(11);doc.setTextColor(...acc);doc.text((x.k==='pre'?'Précommande':'Commande')+' · '+dayLbl(x.d),M+3,y+5.6);y+=10;
x.L.forEach(g=>{need(14);doc.setFont('helvetica','bold');doc.setFontSize(9.5);doc.setTextColor(...mute);doc.text(g.t,M+2,y+4);y+=6;doc.setFontSize(10);g.it.forEach(([p,v,u])=>{need(6.5);doc.setFont('helvetica','normal');doc.setTextColor(...ink);doc.text(doc.splitTextToSize(p,cx1-M-30)[0],M+4,y+4.2);doc.setFont('helvetica','bold');doc.text(v+(u?' '+u:''),cx2,y+4.2,{align:'right'});y+=6});y+=2});y+=4});
const n=doc.getNumberOfPages();for(let i=1;i<=n;i++){doc.setPage(i);doc.setFont('helvetica','normal');doc.setFontSize(8);doc.setTextColor(...mute);doc.text('Page '+i+' / '+n,W-M,297-8,{align:'right'})}
const name='Recap-semaine-'+ymd(wk)+'.pdf';
if(window.Android&&window.Android.savePdf){window.Android.savePdf(doc.output('datauristring').split(',')[1],name);wkmsg('PDF enregistré dans Téléchargements.')}
else if(dl){dl.save({filename:name,data:doc.output('blob')}).then(()=>wkmsg('PDF téléchargé.'),()=>wkmsg('Téléchargement annulé.'))}
else{doc.save(name);wkmsg('PDF téléchargé.')}});
const cmenu=document.getElementById('cmenu'),cform=document.getElementById('cform');let cmk=null,cfm=null;
const findP=k=>{for(const c of CATS)for(const s of c.sups)for(const g of s.groups)for(const it of g[1])if((it[2]||pid(c,s,it[0]))===k)return {c:c.id,s:s.name,g:g[0],p:it[0],u:it[1],k};return null};
const closeC=()=>{cmenu.hidden=true;cmenu.classList.remove('ask');cmk=null};
grid.addEventListener('click',e=>{const b=e.target.closest('.dots');if(!b)return;e.preventDefault();e.stopPropagation();if(cmk===b.dataset.cm&&!cmenu.hidden){closeC();return}
cmk=b.dataset.cm;cmenu.classList.remove('ask');cmenu.hidden=false;const r=b.getBoundingClientRect();const h=cmenu.offsetHeight;cmenu.style.top=Math.max(8,(r.bottom+h+8>innerHeight?r.top-h-4:r.bottom+4))+'px';cmenu.style.right=Math.max(8,innerWidth-r.right)+'px'});
document.addEventListener('click',e=>{if(!cmenu.hidden&&!cmenu.contains(e.target))closeC()});addEventListener('scroll',()=>{if(!cmenu.hidden)closeC()},{passive:true});
const afterC=()=>{rebuildC();mkSups();renderGrid();apply();if(view&&view.t==='sup'&&!SUPS.some(o=>o.n===view.v))view=null;if(view&&view.t==='cat'&&!CATS.some(c=>c.id===view.v))view=null;show(view);showCreset()};
cmenu.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;e.stopPropagation();const k=cmk;
if(b.dataset.a==='del'){cmenu.classList.add('ask');return}if(b.dataset.a==='no'){cmenu.classList.remove('ask');return}
if(b.dataset.a==='yes'){loadCed();const i=ced.add.findIndex(x=>x.k===k);if(i>=0)ced.add.splice(i,1);else{ced.del[k]=1;delete ced.mod[k]}saveCed();delete st.q[k];delete st.u[k];save();closeC();afterC();return}
closeC();openC(b.dataset.a,k)});
const CF=n=>cform.querySelector(`[name="${n}"]`);
const openC=(mode,k)=>{cfm={mode,k};const p=k?findP(k):{c:view&&view.t==='cat'?view.v:(view&&view.t==='sup'?(SUPS.find(o=>o.n===view.v)||{cats:[CATS[0]]}).cats[0].id:CATS[0].id),s:view&&view.t==='sup'?view.v:'',g:'',p:'',u:''};if(!p)return;
CF('c').innerHTML=CAT0.map(c=>`<option value="${c.id}"${c.id===p.c?' selected':''}>${esc(c.name)}</option>`).join('');
const allS=[...new Set(CATS.flatMap(c=>c.sups.map(s=>s.name)))];document.getElementById('csups').innerHTML=allS.map(n=>`<option value="${esc(n)}">`).join('');
const allG=[...new Set(CATS.flatMap(c=>c.sups.flatMap(s=>s.groups.map(g=>g[0]))))].filter(Boolean);document.getElementById('cgroups').innerHTML=allG.map(n=>`<option value="${esc(n)}">`).join('');
const du=defU(p.u);const ul=!du||UNITS.includes(du)?UNITS:[du,...UNITS];CF('u').innerHTML='<option value="">(aucune)</option>'+ul.map(x=>`<option${x===du?' selected':''}>${esc(x)}</option>`).join('');
CF('p').value=p.p;CF('s').value=p.s;CF('g').value=p.g||'';cform.querySelector('h3').textContent=mode==='add'?'Ajouter un produit':mode==='move'?'Déplacer « '+p.p+' »':'Modifier le produit';cform.classList.toggle('move',mode==='move');cform.querySelector('.err').textContent='';cform.hidden=false;(mode==='move'?CF('c'):CF('p')).focus()};
cform.addEventListener('submit',e=>{e.preventDefault();const v={c:CF('c').value,s:CF('s').value.trim(),g:CF('g').value.trim(),p:CF('p').value.trim(),u:CF('u').value};
if(!v.p||!v.s){cform.querySelector('.err').textContent='Indique au moins le nom du produit et le fournisseur.';return}loadCed();
if(cfm.mode==='add')ced.add.push(Object.assign({k:'cmain-'+Date.now().toString(36)},v));else{const a=ced.add.find(x=>x.k===cfm.k);if(a)Object.assign(a,v);else ced.mod[cfm.k]=v;if(st.u[cfm.k]===undefined){}}
saveCed();cform.hidden=true;afterC()});
document.getElementById('ccancel').addEventListener('click',()=>{cform.hidden=true});cform.addEventListener('click',e=>{if(e.target===cform)cform.hidden=true});
document.querySelectorAll('[data-cadd]').forEach(b=>b.addEventListener('click',()=>openC('add',null)));
const creset=document.getElementById('creset');const showCreset=()=>{loadCed();creset.hidden=!(ced.add.length||Object.keys(ced.del).length||Object.keys(ced.mod).length)};showCreset();
creset.addEventListener('click',()=>{if(creset.dataset.c){ced={del:{},mod:{},add:[]};saveCed();delete creset.dataset.c;creset.textContent='Annuler toutes mes modifications de la liste';afterC()}else{creset.dataset.c=1;creset.textContent="Confirmer : revenir à la liste d'origine ?";setTimeout(()=>{delete creset.dataset.c;creset.textContent='Annuler toutes mes modifications de la liste'},4000)}});
const IHK='inv-hist-v1';let htab='cmd';
const rdI=()=>{let o={};try{o=JSON.parse(localStorage.getItem(IHK)||'{}')||{}}catch(e){}if(!o.o||typeof o.o!=='object')o.o={};return o};
const eurF=n=>n.toLocaleString('fr-FR',{minimumFractionDigits:2,maximumFractionDigits:2}).replace(/[\u202f\u00a0]/g,' ')+' €';
const longD=d=>{const x=pd(d);return JOURS[x.getDay()].replace(/^./,c=>c.toUpperCase())+' '+x.getDate()+' '+MOIS[x.getMonth()]+' '+x.getFullYear()};
const hm2=t=>t?new Date(t).toLocaleTimeString('fr-FR',{hour:'2-digit',minute:'2-digit'}):'';
const renderHist=()=>{const R=rd().o,I=rdI().o;const C=Object.entries(R).filter(e=>e[1]&&e[1].k!=='pre'),P=Object.entries(R).filter(e=>e[1]&&e[1].k==='pre'),V=Object.entries(I).filter(e=>e[1]);
const cnt={cmd:C.length,pre:P.length,inv:V.length};document.querySelectorAll('#hist [data-h]').forEach(b=>{b.setAttribute('aria-selected',b.dataset.h===htab);b.querySelector('b').textContent=cnt[b.dataset.h]});
const sortE=a=>a.sort((p,q)=>p[1].d<q[1].d?1:p[1].d>q[1].d?-1:(q[1].at||0)-(p[1].at||0));let h='';
if(htab!=='inv'){const L=sortE(htab==='pre'?P:C);if(!L.length)h='<p class="empty">Aucune '+(htab==='pre'?'précommande':'commande')+' enregistrée pour l\'instant. Elles arrivent ici quand tu exportes la feuille en PDF.</p>';
L.forEach(([id,x])=>{const n=x.L.reduce((a,g)=>a+g.it.length,0);h+='<details><summary><span class="d">'+longD(x.d)+'</span><span class="s">'+esc(x.L.map(g=>g.t.split(' · ')[0]).filter((v,i,a)=>a.indexOf(v)===i).join(', '))+' · '+n+' produit'+(n>1?'s':'')+(x.at?' · exportée à '+hm2(x.at):'')+'</span></summary><table><tbody>';
x.L.forEach(g=>{h+='<tr class="sp"><td colspan="2">'+esc(g.t)+'</td></tr>';g.it.forEach(([p,v,u])=>{h+='<tr><td>'+esc(p)+'</td><td class="n">'+esc(v)+(u?' '+esc(u):'')+'</td></tr>'})});
h+='</tbody></table><div class="ha"><button data-hdel="r|'+id+'">Supprimer</button></div></details>'})}
else{const L=sortE(V);if(!L.length)h='<p class="empty">Aucun inventaire enregistré pour l\'instant. Ils arrivent ici quand tu exportes l\'inventaire (PDF ou Excel).</p>';
L.forEach(([id,x])=>{h+='<details><summary><span class="d">Inventaire du '+longD(x.d).toLowerCase()+'</span><span class="s">'+x.L.length+' produit'+(x.L.length>1?'s':'')+' · '+eurF(x.tot||0)+'</span></summary><table><thead><tr><th>Produit</th><th class="n">Prix unit.</th><th class="n">Quantité</th><th class="n">Valeur</th></tr></thead><tbody>';
let cur='';x.L.forEach(r=>{if(r.s!==cur){cur=r.s;h+='<tr class="sp"><td colspan="4">'+esc(r.s)+'</td></tr>'}h+='<tr><td>'+esc(r.n)+'</td><td class="n">'+(r.pu?eurF(r.pu)+(r.u?' / '+esc(r.u):''):'')+'</td><td class="n">'+String(r.q).replace('.',',')+'</td><td class="n">'+(r.pu?eurF(r.pu*r.q):'')+'</td></tr>'});
h+='</tbody><tfoot><tr><td colspan="3">Valeur totale</td><td class="n">'+eurF(x.tot||0)+'</td></tr></tfoot></table><div class="ha"><button data-hdel="i|'+id+'">Supprimer</button></div></details>'})}
document.getElementById('hbody').innerHTML=h};
document.querySelector('#hist .tabs').addEventListener('click',e=>{const b=e.target.closest('[data-h]');if(!b)return;htab=b.dataset.h;renderHist()});
document.getElementById('hbody').addEventListener('click',e=>{const b=e.target.closest('[data-hdel]');if(!b)return;if(!b.dataset.c){b.dataset.c=1;b.textContent='Confirmer la suppression';setTimeout(()=>{if(b.isConnected){delete b.dataset.c;b.textContent='Supprimer'}},4000);return}
const [t,id]=b.dataset.hdel.split('|');if(t==='r'){const o=rd();delete o.o[id];wr(o)}else{const o=rdI();delete o.o[id];try{localStorage.setItem(IHK,JSON.stringify(o))}catch(er){}}renderHist()});
const MODE=m=>{document.getElementById('menu').hidden=m!==null;document.getElementById('cmdwrap').hidden=m!=='cmd';document.getElementById('inv').hidden=m!=='inv';document.getElementById('wk').hidden=m!=='rec';document.getElementById('hist').hidden=m!=='hist';if(m==='cmd')show(view);if(m==='rec')renderWk();if(m==='hist')renderHist();scrollTo(0,0);window.__mode=m};
document.getElementById('gocmd').addEventListener('click',()=>{view=null;setKind('cmd');MODE('cmd')});
document.getElementById('gopre').addEventListener('click',()=>{view=null;setKind('pre');MODE('cmd')});
document.getElementById('gorec').addEventListener('click',()=>{wk=monday(new Date());MODE('rec')});
document.getElementById('gohist').addEventListener('click',()=>{htab='cmd';MODE('hist')});
document.getElementById('goinv').addEventListener('click',()=>MODE('inv'));
document.addEventListener('click',e=>{if(e.target.closest('[data-menu]'))MODE(null)});
const start=d=>{if(d&&d.q)st=Object.assign({q:{},u:{},x:{},date:''},d);if(!st.u)st.u={};if(!st.x)st.x={};migX();apply();show(view);MODE(null)};
window.__reload=window.__reload||{};const rl=k=>()=>{if(k!==KEY)return;loadSt();apply();if(window.__mode==='cmd')show(view)};window.__reload[KINDK.cmd]=rl(KINDK.cmd);window.__reload[KINDK.pre]=rl(KINDK.pre);window.__reload[RKEY]=()=>{if(window.__mode==='rec'&&!document.activeElement?.closest?.('#wk'))renderWk();if(window.__mode==='hist')renderHist()};window.__reload[CEK]=()=>{if(document.activeElement&&document.activeElement.closest&&document.activeElement.closest('#cform'))return;afterC()};window.__reload['inv-hist-v1']=()=>{if(window.__mode==='hist')renderHist()};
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
html=html.replace('__BRAND__','data:image/png;base64,'+base64.b64encode(open(os.path.join(sys.argv[1],'brand-logo.png'),'rb').read()).decode())
open(sys.argv[2], 'w').write(html.replace('__DATA__', data).replace('__JSPDF__', jspdf))
