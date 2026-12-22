// Prueba de la Unidad 2 en Chrome sin interfaz: node e2e.mjs <ancho> [carpeta-de-capturas]
// Recorre los cuatro temas y las cinco pestañas: errores de JS, MathJax, desborde horizontal fuera de las tablas, widgets.
import {spawn} from 'child_process'; import fs from 'fs'; import os from 'os'; import path from 'path';
const W=+process.argv[2]||1200, SHOT=process.argv[3]||path.join(os.tmpdir(),'u2-shot'), PORT=9500+(W%89);
const PAGE=new URL('../../../../docs/funda-conta/unidad-2.html',import.meta.url).href;
const prof=path.join(os.tmpdir(),'u2-prof-'+PORT); fs.mkdirSync(SHOT,{recursive:true});
const ch=spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',['--headless=new','--remote-debugging-port='+PORT,'--user-data-dir='+prof,'--no-first-run','about:blank'],{stdio:'ignore'});
const zz=t=>new Promise(r=>setTimeout(r,t)); let ok; for(let i=0;i<60&&!ok;i++){await zz(250);ok=await fetch('http://127.0.0.1:'+PORT+'/json/version').catch(()=>0)}
const t=await(await fetch('http://127.0.0.1:'+PORT+'/json/new?about:blank',{method:'PUT'})).json(), w=new WebSocket(t.webSocketDebuggerUrl); await new Promise(r=>w.onopen=r);
let n=0; const p={}, errs=[], cons=[];
w.onmessage=m=>{const d=JSON.parse(m.data); if(d.id) p[d.id](d); else if(d.method==='Runtime.exceptionThrown') errs.push(d.params.exceptionDetails.exception?.description||d.params.exceptionDetails.text); else if(d.method==='Runtime.consoleAPICalled'&&d.params.type==='error') cons.push(d.params.args.map(a=>a.value||a.description).join(' '))};
const c=(method,params={})=>new Promise(r=>{p[++n]=r; w.send(JSON.stringify({id:n,method,params}))});
const ev=async x=>{const r=await c('Runtime.evaluate',{expression:x,returnByValue:true,awaitPromise:true}); if(r.result.exceptionDetails) throw Error(r.result.exceptionDetails.exception?.description||r.result.exceptionDetails.text); return r.result.result.value};
await c('Runtime.enable'); await c('Page.enable');
await c('Emulation.setDeviceMetricsOverride',{width:W,height:900,deviceScaleFactor:1,mobile:W<500});
await c('Page.navigate',{url:PAGE}); await zz(1500);
for(let i=0;i<40&&!(await ev('!!window.__mj'));i++) await zz(250);
const topics=await ev(`[...document.querySelectorAll('.topic')].map(b=>b.dataset.topic)`);
const tabs=['teoria','ejercicios','ejemplos','solucionarios','interactivo'];
for(const tp of topics) for(const tb of tabs){
  await ev(`location.hash='${tp}${tb==='teoria'?'':'-'+tb}'`); await zz(700);
  const r=JSON.parse(await ev(`(async()=>{const z=t=>new Promise(r=>setTimeout(r,t));const pn=document.getElementById('pn-${tp}-${tb}');
    if(!pn) return JSON.stringify({falta:true});
    for(const b of pn.querySelectorAll('.iw-quiz .iw-op:first-child')) b.click();
    for(const b of pn.querySelectorAll('.iw-quiz .iw-next')) b.click();
    for(const s of pn.querySelectorAll('.iw input[type=range]')){s.value=s.max;s.dispatchEvent(new Event('input'));s.value=s.min;s.dispatchEvent(new Event('input'))}
    for(const b of pn.querySelectorAll('.iw-seg button')) b.click();
    await z(300);
    const v=document.documentElement.clientWidth;
    const over=[...pn.querySelectorAll('*')].filter(e=>e.getClientRects().length&&!e.closest('.ctab-wrap,.iw-scroll,.mtab-wrap,.tbl,.iw-plot,mjx-container,.math')&&e.getBoundingClientRect().right>v+1).slice(0,5).map(e=>e.tagName+'.'+e.className+' «'+e.textContent.slice(0,40)+'»');
    const mathOver=[...pn.querySelectorAll('mjx-container')].filter(e=>e.getClientRects().length&&e.getBoundingClientRect().right>v+1&&!e.closest('.ctab-wrap,.math')).length;
    return JSON.stringify({vis:!pn.hidden,art:pn.querySelectorAll('article').length,iw:pn.querySelectorAll('.iw').length,iwVacios:[...pn.querySelectorAll('.iw .iw-body')].filter(b=>!b.children.length).length,
      merr:pn.querySelectorAll('mjx-merror').length,mjSinRender:(pn.innerHTML.match(/\\\\\\(|\\\\\\[/g)||[]).length,sw:document.documentElement.scrollWidth,v,over,mathOver})})()`));
  console.log(W,tp,tb,JSON.stringify(r));
  if(tb==='teoria'||tb==='interactivo'||tb==='ejercicios'){await ev('scrollTo(0,0)'); const H=Math.min(await ev('document.documentElement.scrollHeight'),W<500?9000:6000);
    const s=await c('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip:{x:0,y:0,width:W,height:H,scale:W<500?0.6:0.5}}); fs.writeFileSync(path.join(SHOT,`${W}-${tp}-${tb}.png`),Buffer.from(s.result.data,'base64'))}
}
console.log('errores JS',JSON.stringify(errs)); console.log('consola',JSON.stringify(cons.slice(0,10)));
ch.kill(); process.exit(0);
