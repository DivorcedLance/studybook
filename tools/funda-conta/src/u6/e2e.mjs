// Prueba de la Unidad 6 en Chrome sin interfaz: node e2e.mjs <carpeta-capturas>
import {spawn} from 'child_process'; import fs from 'fs'; import os from 'os'; import path from 'path'; import {fileURLToPath, pathToFileURL} from 'url';
const HERE=path.dirname(fileURLToPath(import.meta.url));
const PAGE=pathToFileURL(path.resolve(HERE,'../../../../docs/funda-conta/unidad-6.html')).href;
const OUT=process.argv[2]||path.join(os.tmpdir(),'u6-shot'); fs.mkdirSync(OUT,{recursive:true});
const PORT=9455, PROF=path.join(OUT,'prof');
const ch=spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',['--headless=new','--remote-debugging-port='+PORT,'--user-data-dir='+PROF,'--no-first-run','--allow-file-access-from-files','about:blank'],{stdio:'ignore'});
const zz=t=>new Promise(r=>setTimeout(r,t)); let ok; for(let i=0;i<60&&!ok;i++){await zz(250);ok=await fetch('http://127.0.0.1:'+PORT+'/json/version').catch(()=>0)}
async function tab(){const t=await(await fetch('http://127.0.0.1:'+PORT+'/json/new?about:blank',{method:'PUT'})).json(),w=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>w.onopen=r);let n=0,p={},errs=[];
 w.onmessage=m=>{const d=JSON.parse(m.data);if(d.id)p[d.id](d);else if(d.method=='Runtime.exceptionThrown')errs.push(d.params.exceptionDetails.exception?.description||d.params.exceptionDetails.text);else if(d.method=='Runtime.consoleAPICalled'&&d.params.type=='error')errs.push('console: '+d.params.args.map(a=>a.value||a.description).join(' '))};
 const c=(method,params={})=>new Promise(r=>{p[++n]=r;w.send(JSON.stringify({id:n,method,params}))});await c('Runtime.enable');await c('Page.enable');
 const ev=async x=>{const r=await c('Runtime.evaluate',{expression:x,returnByValue:true,awaitPromise:true});if(r.result.exceptionDetails)throw Error(r.result.exceptionDetails.exception?.description||JSON.stringify(r.result.exceptionDetails));return r.result.result.value};
 return{c,ev,errs}}
const TOP=['pcga','final'], TABS=['teoria','ejercicios','ejemplos','solucionarios','interactivo'];
const all=[];
for(const W of [360,1200]){
  const t=await tab(); await t.c('Emulation.setDeviceMetricsOverride',{width:W,height:900,deviceScaleFactor:1,mobile:W<500});
  await t.c('Page.navigate',{url:PAGE}); await zz(2500);
  await t.ev(`new Promise(r=>{let k=0;const f=()=>{if(window.__mj||k++>80)r();else setTimeout(f,150)};f()})`);
  for(const tp of TOP) for(const tb of TABS){
    await t.ev(`location.hash='${tp}${tb==='teoria'?'':'-'+tb}'`); await zz(400);
    await t.ev(`new Promise(r=>setTimeout(r,200))`);
    // esperar a que MathJax termine el panel
    await t.ev(`new Promise(r=>{let k=0;const f=()=>{const p=document.getElementById('pn-${tp}-${tb}');const raw=p.innerHTML.includes('\\\\[')&&!p.querySelector('mjx-container');if(!raw||k++>60)r();else setTimeout(f,200)};f()})`);
    await zz(600);
    const r=await t.ev(`(()=>{const p=document.getElementById('pn-${tp}-${tb}');const v=document.documentElement.clientWidth;
      const over=[...p.querySelectorAll('*')].filter(e=>e.getClientRects().length&&!e.closest('.ctab-wrap,.math,.iw-scroll,.tbl,mjx-container')&&e.getBoundingClientRect().right>v+1).slice(0,5).map(e=>e.tagName+'.'+e.className+':'+(e.textContent||'').slice(0,40));
      const txt=[...p.querySelectorAll('.math')].filter(m=>!m.querySelector('mjx-container')).length;
      const err=p.querySelectorAll('mjx-merror,[data-mjx-error]').length;
      return {visible:!p.hidden,sw:document.documentElement.scrollWidth,v,over,mathSinRender:txt,mjx:p.querySelectorAll('mjx-container').length,merr:err,arts:p.querySelectorAll('article').length,iw:p.querySelectorAll('.iw-ready').length,fail:p.querySelectorAll('.iw-fail').length}})()`);
    all.push([W,tp,tb,r]); console.log(W,tp,tb,JSON.stringify(r));
    if(W===360||tb!=='ejercicios'){const H=Math.min(await t.ev('document.documentElement.scrollHeight'),W<500?9000:7000);await t.ev('scrollTo(0,0)');const s=await t.c('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip:{x:0,y:0,width:W,height:H,scale:W<500?0.8:0.6}});fs.writeFileSync(path.join(OUT,`${W}-${tp}-${tb}.png`),Buffer.from(s.result.data,'base64'))}
  }
  // comportamiento: simulacro y prácticas
  await t.ev(`location.hash='final-interactivo'`); await zz(500);
  const sim=await t.ev(`(async()=>{const z=t=>new Promise(r=>setTimeout(r,t));const s=document.querySelector('#iw-fin-sim');const qs=s.querySelectorAll('.sim-q');
    qs.forEach((q,k)=>{if(k%4!==3){const b=q.querySelectorAll('.iw-op');b[k%b.length].click()}});
    s.querySelector('.iw-next').click();await z(100);const res=s.querySelector('.sim-res').textContent;
    s.querySelector('.sim-new').click();await z(100);const n2=s.querySelectorAll('.sim-q').length;
    const c=document.querySelector('#iw-fin-calc');let out=[];for(let i=0;i<30;i++){const ops=c.querySelectorAll('.iw-op');ops[0].click();out.push(ops.length+':'+new Set([...ops].map(o=>o.textContent)).size);c.querySelector('.iw-next').click()}
    return {n:qs.length,res,n2,calc:[...new Set(out)]}})()`);
  console.log(W,'simulacro',JSON.stringify(sim));
  await t.ev(`location.hash='pcga-interactivo'`); await zz(500);
  const pq=await t.ev(`(async()=>{let out=[];for(const id of ['#iw-pc-quiz','#iw-pc-utilidad']){const c=document.querySelector(id);for(let i=0;i<40;i++){const ops=c.querySelectorAll('.iw-op');const ans=[...ops].map(o=>o.textContent);ops[i%ops.length].click();const fb=c.querySelector('.iw-fb').textContent.slice(0,10);out.push(ops.length+':'+new Set(ans).size+':'+(c.querySelectorAll('.iw-op.ok').length));c.querySelector('.iw-next').click()}}return [...new Set(out)]})()`);
  console.log(W,'pcga quiz',JSON.stringify(pq));
  // botones Teoría y enlaces
  const lk=await t.ev(`(async()=>{const z=t=>new Promise(r=>setTimeout(r,t));location.hash='final-solucionarios';await z(300);const b=document.querySelector('#sl-fin-7 .teo-btn');b.click();await z(200);const card=!document.getElementById('teo-card').hidden;document.querySelector('#teo-card .teo-close').click();
    document.querySelector('#pn-pcga-solucionarios [data-goto="sl-fin-7"]')?.click();await z(300);const g=document.querySelector('[data-goto="pc1"]');g&&g.click();await z(300);return {card,hash:location.hash,vis:!document.getElementById('pn-pcga-ejercicios').hidden}})()`);
  console.log(W,'enlaces',JSON.stringify(lk));
  console.log(W,'errores',JSON.stringify(t.errs));
}
ch.kill(); process.exit(0);
