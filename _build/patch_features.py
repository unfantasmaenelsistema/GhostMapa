import pathlib,re
p=pathlib.Path('index.html');s=p.read_text(encoding='utf8')
def rep(old,new,count=1):
    global s
    assert old in s, "NO ENCONTRADO: "+old[:70]
    s=s.replace(old,new,count)

# ---------- CSS ----------
rep(' #chips{display:flex}\n body.open #chips{display:none}\n}\n}\n',' #chips{display:flex}\n body.open #chips{display:none}\n .lg{display:none}.sm{display:inline}\n body.lv #listview{padding-top:112px}\n #term{height:52vh}\n}\n')
css='''.sm{display:none}
.door{transform-box:fill-box;transform-origin:left center;transition:transform .7s cubic-bezier(.3,.8,.3,1)}
.rack:hover .door{transform:scaleX(.6)}
.rack.on .door{transform:scaleX(.07)}
.inner{opacity:0;transition:opacity .6s}
.rack.on .inner{opacity:.3}
#listview{display:none}
body.lv #stage,body.lv #hint,body.lv #chips,body.lv #list,body.lv aside{display:none}
body.lv #listview{display:block;position:absolute;inset:0;overflow:auto;padding:96px 20px 48px;z-index:3}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(310px,1fr));gap:16px;max-width:1240px;margin:0 auto}
.card{background:rgba(10,18,22,.86);border:1px solid var(--line);border-top:3px solid var(--c);border-radius:14px;padding:16px 16px 12px;backdrop-filter:blur(6px)}
.card h2{font:700 18px ui-monospace,Consolas,monospace;color:var(--c)}
.card p{color:var(--mut);margin:4px 0 10px;font-size:14px}
.card ul{list-style:none;padding:0;display:grid;gap:2px;margin:4px 0 8px}
.card li a{color:var(--ink);text-decoration:none;display:block;padding:6px 8px;border-radius:8px}
.card li a:hover{background:#ffffff12}
.card li a small{display:block;color:var(--mut);font-size:12px}
.card details{border-top:1px solid var(--line);padding-top:6px;margin-top:6px}
.card summary{cursor:pointer;color:var(--c);font:600 13px ui-monospace,Consolas,monospace;padding:4px 0}
#lvblog{max-width:1240px;margin:18px auto 0;text-align:center}
#lvblog a{color:var(--acc)}
#guide,#term{position:fixed;z-index:30}
#guide{inset:0;background:rgba(2,6,8,.82);display:flex;align-items:center;justify-content:center;padding:16px}
#guide[hidden],#term[hidden]{display:none}
.gbox{position:relative;background:var(--bg2);border:1px solid var(--line);border-radius:16px;padding:26px;max-width:640px;width:100%;box-shadow:0 20px 60px #000}
.gbox h2{font:700 22px ui-monospace,Consolas,monospace;color:var(--acc)}
.gbox p{color:var(--mut);margin:6px 0 16px}
.gclose{position:absolute;top:12px;right:12px}
.gopts{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.gopts button{text-align:left;background:#0a1216;color:var(--ink);border:1px solid var(--line);border-left:4px solid var(--c);border-radius:12px;padding:14px;cursor:pointer;font:inherit}
.gopts button:hover{border-color:var(--c);background:#101c22}
.gopts b{display:block;font:700 15px ui-monospace,Consolas,monospace;color:var(--c)}
.gopts span{color:var(--mut);font-size:13px}
@media (max-width:520px){.gopts{grid-template-columns:1fr}}
#term{left:50%;bottom:18px;transform:translateX(-50%);width:min(780px,96vw);height:min(380px,60vh);display:flex;flex-direction:column;background:rgba(3,9,7,.95);border:1px solid #1d5c45;border-radius:12px;box-shadow:0 0 40px #3dffb033,0 20px 60px #000;font:14px/1.5 Consolas,ui-monospace,monospace;color:#9dffd0}
.tbar{display:flex;justify-content:space-between;align-items:center;padding:6px 10px;border-bottom:1px solid #123b2d;color:#5fbf97;font-size:12px}
.tbar .btn{padding:2px 8px;font-size:12px}
#tout{flex:1;overflow:auto;padding:10px 12px;white-space:pre-wrap;word-break:break-word}
#tout .cmd{color:#e6fff4}#tout .err{color:#ff8a8a}#tout .dim{color:#5fbf97}
.tin{display:flex;gap:8px;padding:8px 12px;border-top:1px solid #123b2d}
.tin input{flex:1;background:transparent;border:0;color:#e6fff4;font:inherit;outline:0;min-width:0}
@media (max-width:760px){.tin input{font-size:16px}}
@media (prefers-reduced-motion:reduce){.door,.inner{transition:none}}
'''
rep('header{position:absolute;',css+'header{position:absolute;')

# ---------- HTML ----------
rep('<button class="btn" id="tourBtn">▶ Escaneo</button>','<button class="btn ghost" id="guideBtn" aria-haspopup="dialog"><span class="lg">¿Por dónde empiezo?</span><span class="sm" aria-label="¿Por dónde empiezo?">?</span></button>\n    <button class="btn ghost" id="viewBtn" aria-label="Cambiar entre mapa y lista"></button>\n    <button class="btn" id="tourBtn">▶ Escaneo</button>')
rep('<div id="hint">','''<main id="listview" aria-label="Todas las áreas en lista"><div class="cards" id="cards"></div><p id="lvblog" hidden></p></main>

<div id="guide" role="dialog" aria-modal="true" aria-labelledby="gT" hidden>
  <div class="gbox"><button class="btn ghost gclose" aria-label="Cerrar">✕</button>
    <h2 id="gT">¿Por dónde empiezo?</h2><p>Dime qué buscas y te llevo al rack adecuado.</p><div class="gopts" id="gopts"></div></div>
</div>

<div id="term" role="dialog" aria-label="Terminal" hidden>
  <div class="tbar"><span>ghost@sistema — escribe <b>help</b></span><button class="btn ghost" id="tclose" aria-label="Cerrar terminal">✕ esc</button></div>
  <div id="tout" aria-live="polite"></div>
  <label class="tin"><span id="tps">ghost@sistema:~$</span><input id="tcmd" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Comando"></label>
</div>

<div id="hint">''')

# ---------- Rack: puerta + interior ----------
rep('  const units=7, uh=(H-26)/units;','  el("rect",{class:"inner",x:6,y:8,width:W-12,height:H-18,rx:2,fill:col},f);\n  const units=7, uh=(H-26)/units;')
rep('  // cables que cuelgan por el lado','''  // puerta de cristal: se entreabre al pasar el ratón y se abre al elegir el rack
  const door=el("g",{class:"door"},f);
  el("rect",{x:5,y:6,width:W-10,height:H-14,rx:3,fill:"#0a1418","fill-opacity":.34,stroke:"#4a6a72","stroke-width":1.2},door);
  for(let k=0;k<4;k++)el("line",{x1:18+k*18,y1:10,x2:18+k*18,y2:H-12,stroke:"#9bb3ba",opacity:.12},door);
  el("rect",{x:W-15,y:H/2-16,width:3,height:30,rx:1.5,fill:"#9bb3ba"},door);
  // cables que cuelgan por el lado''')
rep('g.addEventListener("click",()=>openRack(r.id));','g.addEventListener("click",()=>userOpen(r.id));')
rep('e.preventDefault();openRack(r.id)}});','e.preventDefault();userOpen(r.id)}});')

# ---------- enlaces (helper) y fill ----------
old=s[s.index('function fill(ul,items){'):s.index('// el fantasma elige')]
new='''function linkEl(a,b,u,small){
  const an=document.createElement("a");an.href=u;
  if(u==="#terminal"){an.addEventListener("click",e=>{e.preventDefault();openTerm()})}
  else{an.target="_blank";an.rel="noopener"}
  an.innerHTML=small?"<span></span><small></small>":"<b></b><span></span>";
  an.firstChild.textContent=a;an.lastChild.textContent=b;return an;
}
function fill(ul,items){
  ul.innerHTML=""; let g=null;
  items.forEach(([a,b,u,grp])=>{
    if(grp&&grp!==g){g=grp;const h=document.createElement("li");h.className="gh";h.textContent=grp;ul.appendChild(h)}
    const li=document.createElement("li");li.appendChild(linkEl(a,b,u));ul.appendChild(li);
  });
}
'''
s=s.replace(old,new,1)

# ---------- closeP / escape / close ----------
rep('function closeP(){$("ghost").style.transform=rest();camReset();document.body.classList.remove("open");cur=null;Object.values(nodes).forEach(n=>n.g.classList.remove("on"))}\n$("close").onclick=()=>{stopTour();closeP()};\naddEventListener("keydown",e=>{if(e.key==="Escape"){stopTour();closeP()}});',
'''function closeP(){$("ghost").style.transform=rest();camReset();document.body.classList.remove("open");cur=null;Object.values(nodes).forEach(n=>n.g.classList.remove("on","dim","match"))}
function userClose(){stopTour();closeP();setHash("")}
$("close").onclick=userClose;
addEventListener("keydown",e=>{if(e.key!=="Escape")return;
  if(!$("term").hidden){closeTerm();return}
  if(!$("guide").hidden){closeGuide();return}
  userClose()});''')

# ---------- búsqueda: modo lista ----------
rep('$("q").addEventListener("input",e=>{\n  const q=e.target.value.trim().toLowerCase();','$("q").addEventListener("input",e=>{\n  const q=e.target.value.trim().toLowerCase();\n  if(view==="list"){listFilter(e.target.value.trim());return}')

# ---------- chips ----------
rep('b.onclick=()=>openRack(r.id);','b.onclick=()=>userOpen(r.id);')

# ---------- bloque nuevo al final ----------
extra='''
/* ---- ENLACES DIRECTOS (#cursos, #lista) y vista Mapa/Lista ---- */
let view="map",hlock=false;
function setHash(h){if(hlock||location.hash.slice(1)===h)return;history.pushState(null,"",location.pathname+location.search+(h?"#"+h:""))}
function userOpen(id){openRack(id);setHash(id)}
function setView(v){
  view=v;document.body.classList.toggle("lv",v==="list");
  $("viewBtn").innerHTML=v==="list"?'<span class="ic">◈</span><span class="lg"> Mapa</span>':'<span class="ic">☰</span><span class="lg"> Lista</span>';
  if(v==="list"){closeP();stopTour()}
}
$("viewBtn").onclick=()=>{setView(view==="map"?"list":"map");setHash(view==="list"?"lista":"")};
function route(){hlock=true;try{const h=location.hash.slice(1);
  if(h==="lista")setView("list");else{setView("map");if(nodes[h])openRack(h);else closeP()}}finally{hlock=false}}
addEventListener("popstate",route);

// vista en lista: una tarjeta por área, con sus grupos desplegables
(()=>{
  const cards=$("cards");
  RACKS.forEach(r=>{
    const sec=document.createElement("section");sec.className="card";sec.style.setProperty("--c",CL[r.id]);
    const h=document.createElement("h2");h.textContent=r.t;const p=document.createElement("p");p.textContent=r.lead;sec.append(h,p);
    const groups=[];r.items.forEach(it=>{const g=it[3]||"";let o=groups.find(x=>x.g===g);if(!o)groups.push(o={g,items:[]});o.items.push(it)});
    groups.forEach((o,gi)=>{
      const ul=document.createElement("ul");
      o.items.forEach(([a,b,u])=>{const li=document.createElement("li");li.dataset.t=(a+" "+b).toLowerCase();li.appendChild(linkEl(a,b,u,true));ul.appendChild(li)});
      if(o.g&&(groups.length>1)){const d=document.createElement("details");if(gi===0)d.open=true;d.dataset.o=gi===0?"1":"";
        const sm=document.createElement("summary");sm.textContent=o.g;d.append(sm,ul);sec.appendChild(d)}
      else sec.appendChild(ul);
    });
    cards.appendChild(sec);
  });
})();
function listFilter(raw){
  const q=raw.toLowerCase(),blog=$("lvblog");
  document.querySelectorAll("#cards .card").forEach(c=>{
    let any=false;
    c.querySelectorAll("li").forEach(li=>{const ok=!q||li.dataset.t.includes(q)||c.querySelector("h2").textContent.toLowerCase().includes(q);li.hidden=!ok;if(ok)any=true});
    c.querySelectorAll("details").forEach(d=>{const vis=[...d.querySelectorAll("li")].some(li=>!li.hidden);d.hidden=!vis;d.open=q?vis:d.dataset.o==="1"});
    c.hidden=!any;
  });
  if(q){blog.hidden=false;blog.innerHTML="";const a=linkEl("Buscar «"+raw+"» en todo el blog →","","https://www.unfantasmaenelsistema.com/?s="+encodeURIComponent(raw));a.removeChild(a.lastChild);blog.appendChild(a)}
  else blog.hidden=true;
}

/* ---- ¿POR DÓNDE EMPIEZO? ---- */
const GUIDE=[
 {t:"Quiero aprender",d:"Cursos y laboratorios gratis, de cero a avanzado",c:"#3dffb0",racks:["academy","cursos"],open:"academy"},
 {t:"Soy docente",d:"Cursos, simuladores y retos para llevar a clase",c:"#4da3ff",racks:["academy","cursos","apps"],open:"apps"},
 {t:"Busco una herramienta",d:"Apps en el navegador o utilidades para Windows",c:"#b673ff",racks:["apps","tienda","github"],open:"apps"},
 {t:"Quiero jugar",d:"Arcades, escape rooms y retos CTF",c:"#ff5ea8",racks:["juegos"],open:"juegos"}
];
let lastFocus=null;
function openGuide(){lastFocus=document.activeElement;$("guide").hidden=false;$("gopts").firstChild.focus()}
function closeGuide(){$("guide").hidden=true;lastFocus&&lastFocus.focus&&lastFocus.focus()}
GUIDE.forEach(o=>{const b=document.createElement("button");b.style.setProperty("--c",o.c);b.innerHTML="<b></b><span></span>";b.firstChild.textContent=o.t;b.lastChild.textContent=o.d;
  b.onclick=()=>{$("guide").hidden=true;
    if(view==="list")setView("map");
    userOpen(o.open);
    Object.entries(nodes).forEach(([id,n])=>{const hit=o.racks.includes(id);n.g.classList.toggle("match",hit);n.g.classList.toggle("dim",!hit)})};
  $("gopts").appendChild(b)});
$("guideBtn").onclick=openGuide;
document.querySelector(".gclose").onclick=closeGuide;
$("guide").addEventListener("click",e=>{if(e.target===$("guide"))closeGuide()});

/* ---- TERMINAL ESCONDIDA (tecla ` , F2 o el rack ???) ---- */
const tout=$("tout"),tcmd=$("tcmd");let cwd="~",hist=[],hi=0;
function tprint(t,c){const d=document.createElement("div");d.textContent=t;if(c)d.className=c;tout.appendChild(d);tout.scrollTop=tout.scrollHeight}
function openTerm(){if(!$("term").hidden)return;$("term").hidden=false;if(!tout.childNodes.length){tprint("Un Fantasma en el Sistema · consola del mapa","dim");tprint("Escribe help para ver los comandos.","dim")}tcmd.focus()}
function closeTerm(){$("term").hidden=true}
$("tclose").onclick=closeTerm;
const findRack=s=>{s=(s||"").toLowerCase();return RACKS.find(r=>r.id===s||r.n.toLowerCase()===s||r.t.toLowerCase().startsWith(s))};
const allItems=()=>RACKS.flatMap(r=>r.items.map(it=>({r,it})));
function setCwd(c){cwd=c;$("tps").textContent="ghost@sistema:"+c+"$"}
function termRun(line){
  tprint("ghost@sistema:"+cwd+"$ "+line,"cmd");
  const parts=line.trim().split(/\\s+/),c=(parts[0]||"").toLowerCase(),arg=parts.slice(1).join(" ");
  const here=cwd==="~"?null:findRack(cwd);
  switch(c){
   case"":break;
   case"help":["Comandos:","  ls [área]      lista las áreas o los enlaces de un área","  cd <área>      entra en un área y abre su panel (cd .. para salir)","  open <n|texto> abre el enlace nº n del área actual, o el primero que coincida","  search <texto> busca en todo el mapa","  nmap           escanea la sala","  lista | mapa   cambia de vista","  clear · exit   limpia / cierra","  ¿Algo más? Prueba cat flag.txt"].forEach(l=>tprint(l));break;
   case"ls":{const r=arg?findRack(arg):here;
     if(arg&&!r){tprint("ls: no existe «"+arg+"»","err");break}
     if(r){let g="";r.items.forEach((it,i)=>{if(it[3]&&it[3]!==g){g=it[3];tprint("— "+g,"dim")}tprint(String(i+1).padStart(3)+"  "+it[0])})}
     else RACKS.forEach(x=>tprint(x.id.padEnd(11)+x.t));break}
   case"cd":if(!arg||arg===".."||arg==="~"){setCwd("~");break}
     {const r=findRack(arg);if(!r){tprint("cd: no existe «"+arg+"»","err");break}setCwd(r.id);if(view==="list")setView("map");userOpen(r.id);tprint("→ "+r.t,"dim")}break;
   case"open":{let url=null,name="";
     if(/^\\d+$/.test(arg)&&here){const it=here.items[+arg-1];if(it){url=it[2];name=it[0]}}
     else if(arg){const r=findRack(arg);if(r&&r.id===arg.toLowerCase()){setCwd(r.id);userOpen(r.id);tprint("→ "+r.t,"dim");break}
       const m=allItems().find(x=>x.it[0].toLowerCase().includes(arg.toLowerCase()));if(m){url=m.it[2];name=m.it[0]}}
     if(!url){tprint("open: no encuentro «"+arg+"»","err");break}
     if(url==="#terminal"){tprint("Ya estás aquí.","dim");break}
     tprint("Abriendo "+name+"…","dim");window.open(url,"_blank","noopener");break}
   case"search":case"grep":{if(!arg){tprint("uso: search <texto>","err");break}
     const q=arg.toLowerCase(),m=allItems().filter(x=>(x.it[0]+" "+x.it[1]).toLowerCase().includes(q));
     if(!m.length){tprint("Sin resultados. Prueba en el blog: "+WEB+"/?s="+encodeURIComponent(arg),"dim");break}
     m.slice(0,15).forEach(x=>tprint(x.r.id.padEnd(10)+x.it[0]));if(m.length>15)tprint("… y "+(m.length-15)+" más","dim");break}
   case"nmap":tprint("Starting scan of ghost-room…","dim");RACKS.forEach((x,i)=>setTimeout(()=>tprint("  "+x.id.padEnd(11)+"up   "+x.items.length+" enlaces"),90*(i+1)));setTimeout(()=>tprint("Scan done: "+RACKS.length+" hosts up","dim"),90*(RACKS.length+2));break;
   case"whoami":tprint("un fantasma en el sistema");break;
   case"pwd":tprint("/sala/"+(cwd==="~"?"":cwd));break;
   case"ping":tprint("64 bytes from fantasma: icmp_seq=1 ttl=0 time=0.0 ms (no se deja cazar)");break;
   case"sudo":tprint("ghost no figura en sudoers. Este incidente será reportado al fantasma.","err");break;
   case"cat":if(arg==="flag.txt"){tprint("GHOST{la_consola_del_mapa}")}else tprint("cat: "+(arg||"")+": no existe","err");break;
   case"lista":setView("list");setHash("lista");tprint("Vista en lista.","dim");break;
   case"mapa":setView("map");setHash("");tprint("Vista de mapa.","dim");break;
   case"clear":tout.innerHTML="";break;
   case"exit":case"quit":closeTerm();break;
   default:tprint(c+": comando no encontrado. Escribe help.","err");
  }
}
tcmd.addEventListener("keydown",e=>{
  if(e.key==="Enter"){const v=tcmd.value;tcmd.value="";if(v.trim()){hist.push(v);hi=hist.length}termRun(v)}
  else if(e.key==="ArrowUp"){if(hi>0){hi--;tcmd.value=hist[hi];e.preventDefault()}}
  else if(e.key==="ArrowDown"){if(hi<hist.length){hi++;tcmd.value=hist[hi]||"";e.preventDefault()}}
  else if(e.key==="Tab"){e.preventDefault();const m=tcmd.value.match(/^(\\S+)\\s+(\\S*)$/);if(m){const r=RACKS.find(x=>x.id.startsWith(m[2].toLowerCase()));if(r)tcmd.value=m[1]+" "+r.id}}
});
addEventListener("keydown",e=>{
  const typing=/INPUT|TEXTAREA/.test((document.activeElement||{}).tagName||"");
  if(e.key==="F2"||(!typing&&(e.key==="`"||e.code==="Backquote"||(e.key==="Dead"&&e.code==="BracketLeft")))){e.preventDefault();$("term").hidden?openTerm():closeTerm()}
});

setView("map");
if(location.hash)route();
'''
rep('/* ---- LISTA PLANA (SEO/accesibilidad) ---- */',extra+'\n/* ---- LISTA PLANA (SEO/accesibilidad) ---- */')
p.write_text(s,encoding='utf8')
print("OK",len(s))
