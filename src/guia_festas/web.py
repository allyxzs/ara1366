"""Trilingual page for ARA 1366 (EN default, PT, ES) — festival calendar."""
PAGE = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1366 — Popular Festivals Guide</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,sans-serif;background:radial-gradient(900px 520px at 10% -10%,#0b3a54,transparent),radial-gradient(820px 520px at 112% 112%,#4a3403,transparent),#07131d;color:#eef8ff}
.wrap{max-width:1180px;margin:auto;padding:22px 18px 40px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#eef8ff;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#38bdf8,#f0b429);color:#160f02}
h1{font-size:clamp(30px,5vw,54px);margin:20px 0 4px;line-height:1.05}.sub{color:#b7d8ee;max-width:760px;line-height:1.55}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px);margin-top:18px;box-shadow:0 18px 44px rgba(0,0,0,.35)}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px;margin-top:18px}
.stat{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:22px;padding:16px;backdrop-filter:blur(12px);min-width:0}
.stat small{display:block;color:#38bdf8;font-weight:800;letter-spacing:.06em;text-transform:uppercase;font-size:12px}
.stat b{font-size:clamp(26px,4vw,40px);display:block;margin-top:6px;overflow-wrap:anywhere}
textarea,input,select{width:100%;border-radius:16px;border:1px solid rgba(255,255,255,.22);background:rgba(0,0,0,.35);color:#eef8ff;padding:13px;font:inherit}
textarea{min-height:128px;font-family:ui-monospace,monospace;font-size:14px}
label{display:block;font-weight:700;margin:12px 0 6px;color:#b7d8ee}
.btn{border:0;border-radius:999px;padding:13px 26px;font-weight:800;background:linear-gradient(90deg,#38bdf8,#f0b429);color:#160f02;cursor:pointer;margin-top:14px}
.note{color:#b7d8ee;font-size:14px;line-height:1.55;margin-top:16px}
.bar{height:12px;border-radius:99px;background:rgba(255,255,255,.15);overflow:hidden;margin-top:8px}
.bar i{display:block;height:100%;background:linear-gradient(90deg,#38bdf8,#f0b429)}
.chip{display:inline-block;padding:5px 12px;border-radius:999px;background:rgba(255,255,255,.1);border:1px solid #38bdf866;margin:3px 4px 3px 0;font-size:13px;font-weight:650}
.row{display:flex;flex-wrap:wrap;gap:8px 14px;justify-content:space-between;padding:13px 16px;border-radius:16px;background:rgba(255,255,255,.06);margin-top:10px}
a{color:#38bdf8}
@media(max-width:640px){.card{padding:16px}h1{font-size:32px}}

.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:8px}
.cell{min-height:64px;border-radius:14px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.1);padding:8px;font-size:13px;min-width:0}
.cell b{color:#7dd3fc}
.cell.hit{background:linear-gradient(150deg,rgba(56,189,248,.35),rgba(240,180,41,.25));border-color:#38bdf8}
.cell span{display:block;font-size:11px;line-height:1.25;overflow-wrap:anywhere}
.timeline{border-left:3px dashed #38bdf8;margin-left:10px;padding-left:22px}
.stop{position:relative;margin:16px 0;background:rgba(255,255,255,.06);border-radius:18px;padding:16px}
.stop:before{content:"";position:absolute;left:-33px;top:20px;width:19px;height:19px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#bae6fd,#38bdf8);box-shadow:0 0 16px #38bdf8}
.stop b.big{font-size:30px;color:#f0b429}
@media(max-width:640px){.cal{grid-template-columns:repeat(5,1fr)}}

</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1366</strong><span style="padding:8px 4px" data-i18n="local"></span></div>
<nav class="pill" aria-label="language"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>

<div class="stats" id="stats"></div>
<section class="card"><h2><span data-i18n="calendar"></span> — <span id="calmonth"></span></h2>
<div class="cal" id="cal"></div></section>
<section class="card"><h2 data-i18n="route"></h2><div class="timeline" id="route"></div></section>
<section class="card"><h2 data-i18n="all"></h2><div id="rows"></div></section>
<section class="card"><h2 data-i18n="tryit"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="run"></button><p id="msg" class="note"></p></section>

<p class="note" data-i18n="limits"></p></div>
<script id="i18n-data" type="application/json">{"en":{"local":"local · private","title":"Popular Festivals Guide","subtitle":"A June-sky festival calendar: your month, days and interests become a chronological route with a story at every stop — private and offline.","calendar":"Festival calendar","route":"Your route","all":"All festivals scored","tryit":"Build your route","tryhint":"Paste JSON like the example ({\"month\":6,\"days\":7,\"interests\":[\"music\",\"food\"],\"festivals\":[...]}).","run":"Guide me","score":"score","day":"day","days_word":"days","cost":"est. cost","stat_stops":"Route stops","stat_days":"Days used","stat_cost":"Total est. cost","month_names":"Jan,Feb,Mar,Apr,May,Jun,Jul,Aug,Sep,Oct,Nov,Dec","ok":"Route updated.","err":"Invalid JSON, empty festivals or values out of range.","limits":"Honest limits: demo towns, dates, costs and stories are fictional. Confirm real dates and conditions with each festival's official channels before traveling."},"pt":{"local":"local · privado","title":"Guia de Festas Populares","subtitle":"Um calendário de festas azul-céu junino: seu mês, dias e interesses viram um roteiro cronológico com uma história em cada parada — privado e offline.","calendar":"Calendário de festas","route":"Seu roteiro","all":"Todas as festas pontuadas","tryit":"Monte seu roteiro","tryhint":"Cole JSON como o exemplo ({\"month\":6,\"days\":7,\"interests\":[\"music\",\"food\"],\"festivals\":[...]}).","run":"Me guie","score":"nota","day":"dia","days_word":"dias","cost":"custo est.","stat_stops":"Paradas do roteiro","stat_days":"Dias usados","stat_cost":"Custo total est.","month_names":"Jan,Fev,Mar,Abr,Mai,Jun,Jul,Ago,Set,Out,Nov,Dez","ok":"Roteiro atualizado.","err":"JSON inválido, festas vazias ou valores fora da faixa.","limits":"Limites honestos: cidades, datas, custos e histórias da demo são fictícios. Confirme datas e condições reais nos canais oficiais de cada festa antes de viajar."},"es":{"local":"local · privado","title":"Guía de Fiestas Populares","subtitle":"Un calendario de fiestas azul cielo junino: tu mes, días e intereses se convierten en una ruta cronológica con una historia en cada parada — privado y sin conexión.","calendar":"Calendario de fiestas","route":"Tu ruta","all":"Todas las fiestas puntuadas","tryit":"Arma tu ruta","tryhint":"Pega JSON como el ejemplo ({\"month\":6,\"days\":7,\"interests\":[\"music\",\"food\"],\"festivals\":[...]}).","run":"Guíame","score":"nota","day":"día","days_word":"días","cost":"costo est.","stat_stops":"Paradas de la ruta","stat_days":"Días usados","stat_cost":"Costo total est.","month_names":"Ene,Feb,Mar,Abr,May,Jun,Jul,Ago,Sep,Oct,Nov,Dic","ok":"Ruta actualizada.","err":"JSON no válido, fiestas vacías o valores fuera de rango.","limits":"Límites honestos: pueblos, fechas, costos e historias de la demo son ficticios. Confirma fechas y condiciones reales en los canales oficiales de cada fiesta antes de viajar."}}</script>
<script>
const I18N=JSON.parse(document.getElementById("i18n-data").textContent);
let lang=localStorage.getItem("ara1366-lang") || "en"; if(!I18N[lang])lang="en";
let data=null;
function esc(s){return String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}

function render(d,t){
 const months=t.month_names.split(",");
 document.getElementById("calmonth").textContent=months[d.month-1];
 document.getElementById("stats").innerHTML=
  '<div class="stat"><small>'+t.stat_stops+'</small><b>'+d.route.length+'</b></div>'+
  '<div class="stat"><small>'+t.stat_days+'</small><b>'+d.days_used+' / '+d.days+'</b></div>'+
  '<div class="stat"><small>'+t.stat_cost+'</small><b>R$ '+d.total_cost.toFixed(0)+'</b></div>';
 const hits={}; d.route.forEach(s=>{if(s.month===d.month)hits[s.day]=s.name;});
 let cells=""; for(let day=1;day<=30;day++){
   cells+='<div class="cell'+(hits[day]?" hit":"")+'"><b>'+day+'</b>'+(hits[day]?'<span>'+esc(hits[day])+'</span>':"")+'</div>';}
 document.getElementById("cal").innerHTML=cells;
 document.getElementById("route").innerHTML=d.route.map(s=>
  '<article class="stop"><b class="big">'+s.score.toFixed(0)+'</b> <strong>'+esc(s.name)+'</strong>'+
  ' · '+esc(s.city)+' ('+esc(s.region)+')<div>'+months[s.month-1]+' '+s.day+' · '+s.duration_days+' '+t.days_word+
  ' · '+t.cost+' R$ '+s.cost.toFixed(0)+'</div><div>'+s.tags.map(x=>'<span class="chip">'+esc(x)+'</span>').join("")+'</div>'+
  '<p class="note">'+esc(s.story[lang])+'</p></article>').join("");
 document.getElementById("rows").innerHTML=d.festivals.map(s=>
  '<div class="row"><span><strong>'+esc(s.name)+'</strong> · '+months[s.month-1]+' '+s.day+'</span><span>'+t.score+' <b>'+s.score.toFixed(0)+'</b></span></div>').join("");
}

function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]||e.dataset.i18n);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render(data,I18N[lang]);}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1366-lang",lang);apply();});

document.getElementById("input").value=JSON.stringify({"month": 6, "days": 7, "interests": ["music", "food"], "festivals": [{"name": "São João do Vale", "city": "Vale do Milho", "region": "Nordeste", "month": 6, "day": 23, "duration_days": 3, "tags": ["music", "food", "dance"], "appeal": 9, "cost": 420, "story": {"en": "Bonfires light the square and quadrilha dancers trade verses until dawn.", "pt": "Fogueiras acendem a praça e as quadrilhas trocam versos até o amanhecer.", "es": "Las hogueras iluminan la plaza y las cuadrillas intercambian versos hasta el amanecer."}}, {"name": "Festa do Divino da Serra", "city": "Serra Clara", "region": "Centro-Oeste", "month": 6, "day": 7, "duration_days": 2, "tags": ["faith", "food"], "appeal": 8, "cost": 260, "story": {"en": "The flag visits every house in town before the great shared lunch.", "pt": "A bandeira visita cada casa da cidade antes do grande almoço partilhado.", "es": "La bandera visita cada casa del pueblo antes del gran almuerzo compartido."}}]},null,2);
function payload(){return JSON.parse(document.getElementById("input").value);}

document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/guide",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload())});
 if(!r.ok)throw 0; data=await r.json(); render(data,I18N[lang]); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
apply();
</script></body></html>
'''
