import re,io
p='index.html'; s=open(p,encoding='utf8').read()
css='''
/* ---- EXTRAS: nuevo, vista previa, partículas, alerta, sonido ---- */
.nw{display:inline-block;margin-left:8px;padding:1px 6px;border-radius:99px;background:#ff4d5e;color:#fff;font:700 10px ui-monospace,Consolas,monospace;letter-spacing:.5px;vertical-align:middle;animation:nwp 1.8s ease-in-out infinite}
@keyframes nwp{50%{box-shadow:0 0 0 4px rgba(255,77,94,.0),0 0 10px 2px rgba(255,77,94,.7)}}
.newtag{animation:nwp2 1.8s ease-in-out infinite}
@keyframes nwp2{50%{opacity:.45}}
#tip{position:fixed;z-index:7;pointer-events:none;background:var(--bg2);border:1px solid var(--line);border-left:3px solid var(--acc,#3dffb0);border-radius:10px;padding:10px 12px;max-width:260px;font-size:13px;opacity:0;transition:opacity .15s;box-shadow:0 8px 30px #000a}
#tip.on{opacity:1}
#tip b{display:block;font:700 13px ui-monospace,Consolas,monospace;color:var(--acc,#3dffb0);margin-bottom:4px}
#tip span{display:block;color:var(--mut);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#tip i{display:block;margin-top:5px;font:11px system-ui;color:var(--mut);opacity:.7;font-style:normal}
.part{animation:rise 5s linear infinite;opacity:0}
@keyframes rise{0%{transform:translate(0,0);opacity:0}15%{opacity:.7}100%{transform:translate(var(--dx),-70px);opacity:0}}
#bg{scale:1.06;translate:var(--bx,0) var(--by,0);transition:translate .25s ease-out}
svg#room{translate:var(--rx,0) var(--ry,0);transition:translate .25s ease-out}
body.alert::before{content:"";position:fixed;inset:0;z-index:4;pointer-events:none;background:radial-gradient(ellipse at center,rgba(255,40,60,.05),rgba(255,20,40,.42));animation:alr .8s ease-in-out infinite}
@keyframes alr{50%{opacity:.25}}
body.alert #bg{filter:hue-rotate(200deg) saturate(2)}
body.alert .rack{filter:drop-shadow(0 0 10px #ff4d5e)}
#alertbar{position:fixed;top:78px;left:50%;transform:translateX(-50%);z-index:8;background:#2a0a10;border:1px solid #ff4d5e;color:#ff8a96;padding:8px 16px;border-radius:99px;font:700 13px ui-monospace,Consolas,monospace;display:none;box-shadow:0 0 24px #ff4d5e66}
body.alert #alertbar{display:block}
#swing{pointer-events:auto;cursor:pointer}
#sndBtn[aria-pressed=true]{border-color:var(--acc);color:var(--acc)}
@media (hover:none){#tip{display:none}}
@media (max-width:760px){#sndBtn{padding:8px 10px}}
@media (prefers-reduced-motion:reduce){.part,.nw,.newtag,body.alert::before{animation:none}.part{display:none}#bg,svg#room{translate:none!important}}
'''
s=s.replace('@media (prefers-reduced-motion:reduce){body.open #swing',css+'@media (prefers-reduced-motion:reduce){body.open #swing',1)
s=s.replace('    <button class="btn" id="tourBtn">','    <button class="btn ghost" id="sndBtn" aria-pressed="false" aria-label="Sonido desactivado" title="Sonido (apagado)">🔇</button>\n    <button class="btn" id="tourBtn">',1)
s=s.replace('<div id="hint">','<div id="tip" role="presentation"></div>\n<div id="alertbar">⚠ ALERTA · intruso en la sala · el fantasma lo tiene controlado</div>\n<div id="hint">',1)
js=r'''
/* ---- EXTRAS ---- */
// 1) Marca «Nuevo»: edita estas dos listas a mano cuando añadas algo reciente
const NEW_RACKS=["cursos","apps"], NEW_ITEMS=["GhostWiFi","GhostWiFiLab"];
NEW_RACKS.forEach(id=>{const n=nodes[id];if(!n)return;
  const lg=el("g",{class:"newtag"},labelsG);
  el("rect",{x:n.cx+34,y:n.cy-34,width:48,height:16,rx:8,fill:"#ff4d5e"},lg);
  const t=el("text",{x:n.cx+58,y:n.cy-22.5,"text-anchor":"middle",style:"font:700 10px ui-monospace,Consolas,monospace;fill:#fff;letter-spacing:.5px"},lg);t.textContent="NUEVO"});
{const _le=linkEl;linkEl=function(a,b,u,sm){const an=_le(a,b,u,sm);
  if(NEW_ITEMS.indexOf(a)>-1){const e=document.createElement("em");e.className="nw";e.textContent="NUEVO";an.firstChild.appendChild(e)}
  return an}}

// 2) Partículas de datos que suben de cada rack (muy tenues)
{const parts=el("g",{"pointer-events":"none"});racksG.after(parts);
 RACKS.forEach((r,i)=>{const n=nodes[r.id];
  for(let k=0;k<3;k++)el("circle",{class:"part",cx:n.cx-40+k*38+(i%3)*4,cy:n.cy+14,r:1.8,fill:CL[r.id],style:`--dx:${(k-1)*10}px;animation-delay:-${((i*1.3+k*1.7)%5).toFixed(1)}s;animation-duration:${4.2+((i+k)%3)*.8}s`},parts)})}

// 3) Vista previa al pasar el ratón
{const tip=$("tip");
 RACKS.forEach(r=>{const g=nodes[r.id].g;
  g.addEventListener("mouseenter",()=>{if(cur===r.id||view==="list")return;
   tip.style.setProperty("--acc",CL[r.id]);tip.innerHTML="";
   const b=document.createElement("b");b.textContent=r.t;tip.appendChild(b);
   r.items.slice(0,3).forEach(it=>{const s=document.createElement("span");s.textContent="• "+it[0];tip.appendChild(s)});
   const i=document.createElement("i");i.textContent="Clic para abrir";tip.appendChild(i);tip.classList.add("on")});
  g.addEventListener("mousemove",e=>{tip.style.left=Math.min(innerWidth-280,e.clientX+16)+"px";tip.style.top=Math.min(innerHeight-120,e.clientY+14)+"px"});
  g.addEventListener("mouseleave",()=>tip.classList.remove("on"));
  g.addEventListener("click",()=>tip.classList.remove("on"))})}

// 4) Paralaje suave con el ratón (solo escritorio, sin reduced-motion)
if(matchMedia("(hover:hover) and (min-width:761px)").matches&&!matchMedia("(prefers-reduced-motion:reduce)").matches){
 addEventListener("mousemove",e=>{const x=e.clientX/innerWidth-.5,y=e.clientY/innerHeight-.5,d=document.documentElement.style;
  d.setProperty("--bx",(-x*18).toFixed(1)+"px");d.setProperty("--by",(-y*12).toFixed(1)+"px");
  d.setProperty("--rx",(x*8).toFixed(1)+"px");d.setProperty("--ry",(y*5).toFixed(1)+"px")})}

// 5) Sonido opcional (apagado por defecto): zumbido de sala, clic y sirena
let AC=null,hum=null,snd=false;
function sndOn(){
  if(!AC){AC=new (window.AudioContext||window.webkitAudioContext)()}
  if(AC.state==="suspended")AC.resume();
  if(!hum){const g=AC.createGain();g.gain.value=0;g.connect(AC.destination);
    [50,100.4,150.7].forEach((f,i)=>{const o=AC.createOscillator();o.type="sine";o.frequency.value=f;const og=AC.createGain();og.gain.value=[.5,.25,.12][i];o.connect(og);og.connect(g);o.start()});
    hum=g}
  hum.gain.setTargetAtTime(.035,AC.currentTime,.4);
}
function sndOff(){if(hum)hum.gain.setTargetAtTime(0,AC.currentTime,.2)}
function beep(f=880,ms=70,v=.06){if(!snd||!AC)return;const o=AC.createOscillator(),g=AC.createGain(),t=AC.currentTime;
  o.type="square";o.frequency.value=f;g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0001,t+ms/1000);o.connect(g);g.connect(AC.destination);o.start(t);o.stop(t+ms/1000+.02)}
function siren(sec){if(!snd||!AC)return;const o=AC.createOscillator(),g=AC.createGain(),t=AC.currentTime;
  o.type="sawtooth";g.gain.setValueAtTime(.04,t);g.gain.linearRampToValueAtTime(0,t+sec);o.connect(g);g.connect(AC.destination);
  for(let k=0;k<sec*2;k++)o.frequency.linearRampToValueAtTime(k%2?620:940,t+(k+1)*.5);o.start(t);o.stop(t+sec)}
$("sndBtn").onclick=()=>{snd=!snd;const b=$("sndBtn");b.setAttribute("aria-pressed",snd);b.textContent=snd?"🔊":"🔇";
  b.setAttribute("aria-label",snd?"Sonido activado":"Sonido desactivado");b.title=snd?"Sonido (encendido)":"Sonido (apagado)";
  if(snd){sndOn();beep(660,90)}else sndOff()};
{const _uo=userOpen;userOpen=function(id){beep(880,60);_uo(id)}}

// 6) Alerta roja: tres clics seguidos al fantasma
{let clicks=[],al=null;
 $("swing").addEventListener("click",()=>{const t=Date.now();clicks=clicks.filter(x=>t-x<1800);clicks.push(t);
  if(clicks.length>=3){clicks=[];document.body.classList.add("alert");siren(4);clearTimeout(al);al=setTimeout(()=>document.body.classList.remove("alert"),4500)}})}

// 7) Teclado: «/» busca, ← → cambian de rack
addEventListener("keydown",e=>{
  if(e.ctrlKey||e.metaKey||e.altKey)return;
  const tag=(e.target.tagName||"").toLowerCase(), typing=tag==="input"||tag==="textarea";
  if(typing||!$("term").hidden||!$("guide").hidden)return;
  if(e.key==="/"){e.preventDefault();$("q").focus();return}
  if(view==="list")return;
  if(e.key==="ArrowRight"||e.key==="ArrowLeft"){e.preventDefault();
    const ids=RACKS.map(r=>r.id),i=ids.indexOf(cur),n=e.key==="ArrowRight"?(i+1)%ids.length:(i<=0?ids.length-1:i-1);
    userOpen(ids[n]);nodes[ids[n]].g.focus({preventScroll:true})}
});

'''
s=s.replace('/* ---- LISTA PLANA',js+'/* ---- LISTA PLANA',1)
open(p,'w',encoding='utf8').write(s)
print('ok')
