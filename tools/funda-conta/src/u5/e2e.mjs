// Prueba de unidad-5.html en Chrome sin interfaz.
// Uso: node e2e.mjs [tema|all] [anchos separados por coma] [carpeta de capturas]
//   node e2e.mjs all 360,1200 C:/ruta/shot
// Por cada ancho, tema y pestaña: errores de JavaScript, MathJax sin renderizar, desborde horizontal fuera de las zonas
// que se desplazan (.ctab-wrap, .iw-scroll, .math, .tbl, .mtab-wrap) y elementos interactivos que no cargaron.
// La barra de pestañas (.tabs) y la de unidades (.units) se excluyen: a 360 px desbordan en todo el sitio (también en Mate Nive).
process.on('unhandledRejection', e => { console.log('FALLO', e.message); process.exit(1) });
import { spawn } from 'child_process'; import fs from 'fs'; import os from 'os'; import path from 'path';
const TOP = process.argv[2] || 'all', WS = (process.argv[3] || '360,1200').split(',').map(Number);
const SHOT = process.argv[4] || '';
const URLP = process.env.U5PAGE ? new URL(process.env.U5PAGE).href : new URL('../../../../docs/funda-conta/unidad-5.html', import.meta.url).href;
const PORT = 9400 + Math.floor(Math.random() * 400);
const prof = fs.mkdtempSync(path.join(os.tmpdir(), 'u5e2e-'));
const ch = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', ['--headless=new', '--remote-debugging-port=' + PORT, '--user-data-dir=' + prof, '--no-first-run', '--allow-file-access-from-files', 'about:blank'], { stdio: 'ignore' });
const zz = t => new Promise(r => setTimeout(r, t));
let ok; for (let i = 0; i < 60 && !ok; i++) { await zz(250); ok = await fetch('http://127.0.0.1:' + PORT + '/json/version').catch(() => 0) }
async function tab() {
  const t = await (await fetch('http://127.0.0.1:' + PORT + '/json/new?about:blank', { method: 'PUT' })).json(), w = new WebSocket(t.webSocketDebuggerUrl);
  await new Promise(r => w.onopen = r); let n = 0, p = {}, errs = [];
  w.onmessage = m => { const d = JSON.parse(m.data); if (d.id) p[d.id](d); else if (d.method == 'Runtime.exceptionThrown') errs.push(d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text); else if (d.method == 'Runtime.consoleAPICalled' && d.params.type == 'error') errs.push('console: ' + d.params.args.map(a => a.value || a.description).join(' ')) };
  const c = (method, params = {}) => new Promise(r => { p[++n] = r; setTimeout(() => r({ result: { exceptionDetails: { exception: { description: 'TIEMPO ' + method } } } }), 30000); w.send(JSON.stringify({ id: n, method, params })) });
  await c('Runtime.enable'); await c('Page.enable');
  const ev = async x => { const r = await c('Runtime.evaluate', { expression: x, returnByValue: true, awaitPromise: true }); if (r.result.exceptionDetails) throw Error(r.result.exceptionDetails.exception.description); return r.result.result.value };
  return { c, ev, errs }
}
if (SHOT) fs.mkdirSync(SHOT, { recursive: true });
const TABS = ['teoria', 'ejercicios', 'ejemplos', 'solucionarios', 'interactivo'];
let bad = 0;
for (const W of WS) {
  const t = await tab();
  await t.c('Emulation.setDeviceMetricsOverride', { width: W, height: 900, deviceScaleFactor: 1, mobile: false });
  await t.c('Page.navigate', { url: URLP }); await zz(2500);
  const topics = await t.ev(`[...document.querySelectorAll('.topic')].map(b=>b.dataset.topic)`);
  for (const tp of topics) {
    if (TOP != 'all' && TOP != tp) continue;
    for (const tb of TABS) {
      const r = await t.ev(`(async()=>{const z=t=>new Promise(r=>setTimeout(r,t));
        document.querySelector('.topic[data-topic="${tp}"]').click(); await z(60);
        const b=document.querySelector('.tab[data-tab="${tb}"]'); if(b.hidden) return JSON.stringify({sin:true}); b.click();
        const pn=document.getElementById('pn-${tp}-${tb}');
        let k=0; for(;k<120;k++){ await z(250); const tx=pn.textContent; if(window.__mj && !/\\\\\\(|\\\\\\[/.test(tx)) break; }
        await z(400);
        const v=innerWidth, sc='.ctab-wrap,.iw-scroll,.math,.tbl,.mtab-wrap,mjx-container,.tabs,.units';
        const o=[...document.body.querySelectorAll('*')].filter(e=>e.getClientRects().length&&!e.closest(sc)&&e.getBoundingClientRect().right>v+1).slice(0,5).map(e=>e.tagName+'.'+e.className+':'+(e.textContent||'').slice(0,40));
        const raw=(pn.textContent.match(/\\\\[\\(\\[][^]{0,40}/g)||[]).slice(0,3);
        return JSON.stringify({sw:document.documentElement.scrollWidth,v,o,mj:k,raw,merr:pn.querySelectorAll('mjx-merror').length,iwfail:pn.querySelectorAll('.iw-fail').length,arts:pn.querySelectorAll('article').length,iw:pn.querySelectorAll('.iw').length,H:document.documentElement.scrollHeight})})()`);
      const R = JSON.parse(r);
      const prob = !R.sin && (R.o.length || R.raw.length || R.merr || R.iwfail);
      if (prob) bad++;
      console.log((prob ? '!! ' : 'ok ') + W + ' ' + tp + '/' + tb + ' ' + r);
      if (SHOT && !R.sin) {
        const H = Math.min(R.H, W < 500 ? 14000 : 9000);
        await t.ev('scrollTo(0,0)');
        const s = await t.c('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: 0, y: 0, width: W, height: H, scale: 1 } });
        if (s.result?.data) fs.writeFileSync(path.join(SHOT, `${W}-${tp}-${tb}.png`), Buffer.from(s.result.data, 'base64'));
      }
    }
  }
  if (t.errs.length) { bad++; console.log('!! errores JS ' + W + ': ' + JSON.stringify(t.errs.slice(0, 10))) } else console.log('sin errores JS a ' + W + ' px');
}
ch.kill(); try { fs.rmSync(prof, { recursive: true, force: true }) } catch (_) { }
console.log(bad ? 'PROBLEMAS: ' + bad : 'TODO OK'); process.exit(0);
