// Prueba de docs/funda-conta/unidad-4.html en Chrome sin interfaz.
// Uso: node tools/funda-conta/src/u4/e2e.mjs <ancho> [carpeta-capturas]
import {spawn} from 'child_process'; import fs from 'fs'; import path from 'path'; import {fileURLToPath, pathToFileURL} from 'url';
const W = +process.argv[2] || 1200, OUT = process.argv[3] || '', PORT = 9400 + (W % 97);
const HERE = path.dirname(fileURLToPath(import.meta.url));
const URL_ = pathToFileURL(path.resolve(HERE, '../../../../docs/funda-conta/unidad-4.html')).href;
const prof = path.join(process.env.TEMP || '.', 'u4prof' + PORT);
const ch = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', ['--headless=new', '--remote-debugging-port=' + PORT, '--user-data-dir=' + prof, '--no-first-run', '--allow-file-access-from-files', 'about:blank'], {stdio: 'ignore'});
const zz = t => new Promise(r => setTimeout(r, t));
let ok; for (let i = 0; i < 40 && !ok; i++) { await zz(250); ok = await fetch('http://127.0.0.1:' + PORT + '/json/version').catch(() => 0) }
const t = await (await fetch('http://127.0.0.1:' + PORT + '/json/new?about:blank', {method: 'PUT'})).json();
const w = new WebSocket(t.webSocketDebuggerUrl); await new Promise(r => w.onopen = r);
let n = 0; const p = {}, errs = [];
w.onmessage = m => { const d = JSON.parse(m.data); if (d.id) p[d.id](d); else if (d.method == 'Runtime.exceptionThrown') errs.push(d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text); else if (d.method == 'Runtime.consoleAPICalled' && d.params.type == 'error') errs.push('console: ' + d.params.args.map(a => a.value || a.description).join(' ')) };
const c = (method, params = {}) => new Promise(r => { p[++n] = r; w.send(JSON.stringify({id: n, method, params})) });
const ev = async x => { const r = await c('Runtime.evaluate', {expression: x, returnByValue: true, awaitPromise: true}); if (r.result.exceptionDetails) throw Error(r.result.exceptionDetails.exception?.description || JSON.stringify(r.result.exceptionDetails)); return r.result.result.value };
await c('Runtime.enable'); await c('Page.enable');
await c('Emulation.setDeviceMetricsOverride', {width: W, height: 900, deviceScaleFactor: 1, mobile: W < 500});
await c('Page.navigate', {url: URL_}); await zz(2500);
const topics = await ev(`[...document.querySelectorAll('.topic')].map(b=>b.dataset.topic)`);
const tabs = ['teoria', 'ejercicios', 'ejemplos', 'solucionarios', 'interactivo'];
const rep = [];
for (const tp of topics) for (const tb of tabs) {
  await ev(`document.querySelector('.topic[data-topic="${tp}"]').click()`); await zz(150);
  await ev(`document.querySelector('.tab[data-tab="${tb}"]').click()`); await zz(300);
  // esperar MathJax del panel
  for (let k = 0; k < 40; k++) { const pend = await ev(`(()=>{const p=document.getElementById('pn-${tp}-${tb}');return p&&p.querySelectorAll('mjx-container').length>0||!/\\\\\\(|\\\\\\[/.test(p.textContent)})()`); if (pend) break; await zz(250) }
  await zz(400);
  const r = await ev(`(()=>{const p=document.getElementById('pn-${tp}-${tb}');const v=${W};
    const vis=p&&!p.hidden;
    const over=[...p.querySelectorAll('*')].filter(e=>e.getClientRects().length&&!e.closest('.ctab-wrap')&&!e.closest('.iw-scroll')&&!e.closest('.tbl')&&!e.closest('mjx-container')&&e.getBoundingClientRect().right>v+1).slice(0,3).map(e=>e.tagName+'.'+e.className+': '+e.textContent.slice(0,40));
    const iw=[...p.querySelectorAll('.iw')].map(s=>s.dataset.iw+':'+s.querySelector('.iw-body').children.length);
    const merr=p.querySelectorAll('mjx-merror,[data-mjx-error]').length;
    const raw=(p.innerText.match(/\\\\\\(|\\\\\\[|\\\\(az|ma|na|mo|ve)\\{/g)||[]).length;
    return {vis,sw:document.documentElement.scrollWidth,v,over,iw,merr,raw,arts:p.querySelectorAll('article').length,H:document.documentElement.scrollHeight}})()`);
  rep.push([tp, tb, r]);
  if (tb == 'interactivo') {
    // responder una pregunta de cada práctica y pedir otra
    const q = await ev(`(()=>{const p=document.getElementById('pn-${tp}-interactivo');let k=0;p.querySelectorAll('.iw-quiz').forEach(z=>{for(let j=0;j<5;j++){const b=z.querySelector('.iw-op');if(b){b.click();k++}const nx=z.querySelector('.iw-next');if(nx)nx.click()}});
      p.querySelectorAll('.iw input[type=range]').forEach(i=>{i.value=i.max;i.dispatchEvent(new Event('input',{bubbles:true}));i.value=i.min;i.dispatchEvent(new Event('input',{bubbles:true}))});
      p.querySelectorAll('.iw-seg button').forEach(b=>b.click());
      p.querySelectorAll('.u4-orden .iw-op').forEach(b=>b.click());
      return k})()`);
    rep.push([tp, 'quiz-clicks', q]);
  }
  if (OUT && (tb == 'teoria' || tb == 'interactivo' || (tb == 'ejercicios') || tb == 'solucionarios')) {
    fs.mkdirSync(OUT, {recursive: true});
    await ev('scrollTo(0,0)');
    const H = Math.min(r.H, W < 500 ? 14000 : 9000);
    const s = await c('Page.captureScreenshot', {format: 'png', captureBeyondViewport: true, clip: {x: 0, y: 0, width: W, height: H, scale: W < 500 ? 1 : 0.6}});
    fs.writeFileSync(path.join(OUT, `${W}-${tp}-${tb}.png`), Buffer.from(s.result.data, 'base64'));
  }
}
// teoría flotante y saltos
const extra = await ev(`(async()=>{const z=t=>new Promise(r=>setTimeout(r,t));document.querySelector('.topic[data-topic="ajustes"]').click();document.querySelector('.tab[data-tab="ejercicios"]').click();await z(300);
  const b=document.querySelector('#pn-ajustes-ejercicios .teo-btn');b.click();await z(800);const card=document.getElementById('teo-card');const o1=!card.hidden&&card.querySelector('.teo-body').textContent.length;
  document.querySelector('#pn-ajustes-ejercicios .sim-btn[data-goto]').click();await z(500);return {card:o1,tab:document.querySelector('.tab[aria-selected=true]').dataset.tab,hash:location.hash}})()`);
console.log(JSON.stringify(rep.map(([a, b, r]) => [a, b, r]), null, 0).replace(/\],\[/g, '],\n['));
console.log('extra', JSON.stringify(extra));
console.log('errores', JSON.stringify(errs));
ch.kill(); process.exit(0);
