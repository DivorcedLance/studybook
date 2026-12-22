"""Copia los videos de manim_lab a docs/funda-conta/videos/ (720p, liviano) y los inserta en la teoría de cada tema.

En cada página, el marcador <!-- video:<tema> --> (o el bloque <!-- video:<tema> -->…<!-- /video:<tema> -->)
se reemplaza por la caja del video si el mp4 existe. Se puede correr las veces que haga falta.
Uso: python tools/funda-conta/videos.py [--sin-copiar]
"""
import os, re, sys, subprocess, json, glob
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WEB = os.path.join(ROOT, 'docs', 'funda-conta')
# carpeta de los mp4 de manim_lab: variable MANIM_VIDEOS o, por defecto, manim_lab junto a este repo
SRC = os.environ.get('MANIM_VIDEOS', os.path.join(os.path.dirname(ROOT), 'manim_lab', 'videos', 'clases', 'fundamentos-contabilidad'))
VID = {  # tema: (archivo en manim_lab, título)
 'ecuacion': ('01_ecuacion_contable.mp4', 'La ecuación contable'),
 'esf': ('02_estado_situacion_financiera.mp4', 'El estado de situación financiera'),
 'resultados': ('03_estado_resultados.mp4', 'El estado de resultados'),
 'patrimonio': ('04_cambios_patrimonio.mp4', 'Cambios en el patrimonio'),
 'flujo': ('05_flujo_efectivo.mp4', 'El flujo de efectivo'),
 'integracion': ('06_cuatro_estados.mp4', 'Cómo se conectan los cuatro estados'),
 'asientos': ('07_asientos.mp4', 'Asientos y partida doble'),
 'mercaderia': ('08_mercaderia.mp4', 'Compra y venta de mercadería'),
 'comprobacion': ('09_balance_comprobacion.mp4', 'Mayor y balance de comprobación'),
 'ajustes': ('10_ajustes.mp4', 'Asientos de ajuste'),
 'constructivo': ('11_balance_constructivo.mp4', 'El balance constructivo'),
 'cierre': ('12_cierre.mp4', 'El cierre contable'),
 'costos': ('13_costos_produccion.mp4', 'Costos de producción'),
 'cvu': ('14_costo_volumen_utilidad.mp4', 'Costo-volumen-utilidad'),
 'ratios': ('15_analisis_financiero.mp4', 'Análisis de estados financieros'),
 'pcga': ('16_pcga.mp4', 'Principios contables'),
}
# videos de preguntas resueltas: se insertan al final del artículo del solucionario (página, id del artículo)
SOL = {  # clave: (archivo en manim_lab, título, página, id del artículo)
 'sol-pc1': ('21_sol_pc1.mp4', 'PC1 2026-1 resuelta paso a paso', 'unidad-1.html', 'sl-esf-1'),
 'sol-pc2': ('22_sol_pc2.mp4', 'PC2 2026-1 resuelta paso a paso', 'unidad-2.html', 'sl-efe-1'),
 'sol-pc4': ('23_sol_pc4.mp4', 'PC4 2026-1: cuatro ajustes (preguntas 1a, 1b, 1d y 1e)', 'unidad-4.html', 'sl-aj-1'),
 'sol-pc5': ('24_sol_pc5.mp4', 'PC5 2026-1: punto de equilibrio y utilidad meta (3.1 y 3.2)', 'unidad-5.html', 'sl-cvu-1'),
}
for k, (f, title, pg, art) in SOL.items(): VID[k] = (f, title)
os.makedirs(os.path.join(WEB, 'videos'), exist_ok=True)
def dur(p):
    try:
        s = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout.strip())
        return '%d:%02d' % (s // 60, s % 60)
    except Exception: return ''
copy = '--sin-copiar' not in sys.argv
have = {}
for t, (f, title) in VID.items():
    src, dst, jpg = os.path.join(SRC, f), os.path.join(WEB, 'videos', t + '.mp4'), os.path.join(WEB, 'videos', t + '.jpg')
    if copy and os.path.exists(src) and (not os.path.exists(dst) or os.path.getmtime(src) > os.path.getmtime(dst)):
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-vf', 'scale=1280:-2,fps=30', '-c:v', 'libx264', '-preset', 'slow', '-crf', '27', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', dst], check=True)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', '6', '-i', dst, '-frames:v', '1', '-vf', 'scale=960:-2', '-q:v', '4', jpg], check=True)
        print('video:', t, os.path.getsize(dst) // 1024, 'KB')
    if os.path.exists(dst): have[t] = (title, dur(dst))
for page in sorted(glob.glob(os.path.join(WEB, 'unidad-*.html'))):
    s = open(page, encoding='utf-8').read(); o = s
    def rep(m):
        t = m.group(1)
        if t not in have: return '<!-- video:%s -->' % t
        title, d = have[t]
        box = ('<div class="box vid" id="v-%s"><h2>Video · %s</h2><video controls preload="none" playsinline poster="videos/%s.jpg" src="videos/%s.mp4"></video>'
               '<p class="vid-meta">Sin audio: se entiende leyendo la pantalla%s. Pausa cuando quieras para copiar el paso.</p></div>') % (t, title, t, t, (' · ' + d) if d else '')
        return '<!-- video:%s -->%s<!-- /video:%s -->' % (t, box, t)
    for k, (f, title, pg, art) in SOL.items():  # pone el marcador al final del artículo si falta
        if pg != os.path.basename(page) or k not in have or '<!-- video:%s -->' % k in s: continue
        i = s.find('id="%s"' % art)
        if i < 0: print('AVISO: no encuentro', art, 'en', pg); continue
        j = s.find('</article>', i)
        s = s[:j] + '<!-- video:%s -->' % k + s[j:]
    s = re.sub(r'<!-- video:([a-z0-9-]+) -->(?:.*?<!-- /video:\1 -->)?', rep, s, flags=re.S)
    if s != o: open(page, 'w', encoding='utf-8', newline='\n').write(s); print('página:', os.path.basename(page))
print('videos disponibles:', ', '.join(have) or 'ninguno')
