"""Genera la tapa completa (contratapa + lomo + portada) de cada libro para imprenta.

Uso: python3 tapa.py <repo> <salida> <lomo_mm>
Medidas: A5 (148 x 210 mm) con 3 mm de sangrado por lado.
"""
import base64, html, io, sys
import qrcode
import yaml

REPO, OUT, LOMO = sys.argv[1], sys.argv[2], float(sys.argv[3])
SANGRADO = 3
W_PANEL, H_PANEL = 148, 210

def codigo(path, n=90):
    lineas = [l.rstrip() for l in open(path, encoding="utf-8") if l.strip()]
    return html.escape("\n".join(lineas[:n]))

def qr_data(url):
    q = qrcode.QRCode(border=1, box_size=20)
    q.add_data(url); q.make(fit=True)
    b = io.BytesIO(); q.make_image(fill_color="#0D1117", back_color="#FBFAF5").save(b, "PNG")
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()

def fila(a, b=""):
    return f'<div class="row"><span>{html.escape(a)}</span><span class="ok">{html.escape(b)}</span></div>'

def fila_plana(a, b):
    return f'<div class="row"><span>{html.escape(a)}</span><span>{html.escape(b)}</span></div>'

LIBROS = {
 "libro1": dict(
   titulo="Programar<br><span class='b'>desde cero_</span>", titulo_lomo="PROGRAMAR DESDE CERO",
   sub="Lógica y Python con retos guiados", autor_sub="Manual práctico · primeros semestres",
   vol="1", acento="#3DDC84", ok="#1E8C55", codec="rgba(61,220,132,.5)", glow="rgba(61,220,132,.16)",
   rot="-4deg", sello="#D9483B", sx="418px", sy="250px", srot="12deg",
   sello_txt="PAGADO<small>CON PRÁCTICA</small>", codigo="../caserito/v1/caserito.py",
   ticket=('<div class="c tienda">Caserito</div><div class="c dim">Tienda de Don Julio · Ticket 0001</div><div class="hr"></div>'
     + '<div class="row dim"><span>CANT DESCRIPCIÓN</span><span></span></div>'
     + fila("1 x  algoritmos","✓")+fila("1 x  variables y tipos","✓")+fila("1 x  if / elif / else","✓")
     + fila("1 x  while y for","✓")+fila("1 x  funciones","✓")+fila("1 x  listas y dicts","✓")
     + fila("1 x  archivos CSV","✓")+fila("1 x  try / except","✓")+fila("20 x errores corregidos","✓")
     + '<div class="hr"></div>'+fila_plana("SUBTOTAL","10 caps.")+fila_plana('DESC. "desde cero"',"-100%")
     + '<div class="hr"></div><div class="row tot"><span>TOTAL</span><span>1 PROGRAMADOR/A</span></div><div class="hr"></div>'
     + '<div class="c">¡Gracias por su compra!</div><div class="c dim">&gt;&gt;&gt; print("Hola, mundo")</div><div class="bar"></div>')),
 "libro2": dict(
   titulo="Del programa<br><span class='b'>al producto_</span>", titulo_lomo="DEL PROGRAMA AL PRODUCTO",
   sub="Desarrollo de software paso a paso", autor_sub="Manual práctico · nivel intermedio",
   vol="2", acento="#FFB547", ok="#1E8C55", codec="rgba(255,181,71,.48)", glow="rgba(255,181,71,.15)",
   rot="3.5deg", sello="#1E8C55", sx="60px", sy="262px", srot="-12deg",
   sello_txt="APROBADO<small>REVISIÓN DE CÓDIGO</small>", codigo="../caserito/v2/caserito/almacen.py",
   ticket=('<div class="c tienda">Caserito v2</div><div class="c dim">$ git log --oneline · rama main</div><div class="hr"></div>'
     + fila("9f3c2a1 historias de usuario","✓")+fila("4b7e910 tablero y sprints","✓")+fila("c95d1b4 diseño en capas","✓")
     + fila("3f0e6aa código limpio","✓")+fila("a41c9d2 19 pruebas pytest","✓")+fila("7be20f1 SQLite + transacción","✓")
     + fila("e2d8b55 integración continua","✓")+fila("1a0f7c3 tag v2.0.0","✓")
     + '<div class="hr"></div>'+fila_plana("PULL REQUESTS","fusionados")+fila_plana("CONFLICTOS","resueltos")
     + '<div class="hr"></div><div class="row tot"><span>TOTAL</span><span>1 PRODUCTO</span></div><div class="row"><span></span><span class="dim">hecho en equipo</span></div><div class="hr"></div>'
     + '<div class="c">CI: <span class="ok">● todas las pruebas pasan</span></div><div class="bar"></div>')),
}

CSS = """
@page { margin: 0; size: %(W)smm %(H)smm; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { width: %(W)smm; height: %(H)smm; }
body { background: #0D1117; font-family: "JetBrains Mono", monospace; position: relative; overflow: hidden;
  -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.fondo { position: absolute; inset: 0; font-size: 7.6px; line-height: 1.45; white-space: pre; color: var(--codec); overflow: hidden; }
.fondo.f2 { inset: -20px; font-size: 10.5px; background: #0D1117; }
.panel { position: absolute; top: %(S)smm; width: 148mm; height: 210mm; }
.frente { left: calc(%(S)smm + 148mm + %(L)smm); }
.contra { left: %(S)smm; }
.lomo { position: absolute; top: 0; left: calc(%(S)smm + 148mm); width: %(L)smm; height: %(H)smm; background: #0D1117; }
.lomo .txt { position: absolute; left: 50%%; top: 50%%; transform: translate(-50%%, -50%%) rotate(90deg); white-space: nowrap;
  font-size: %(LF)smm; font-weight: 800; color: #F2F4F3; letter-spacing: .06em; }
.lomo .txt b { color: var(--acc); }
/* Portada: diseño original de 620 x 877 px escalado a 148 mm */
.escala { position: absolute; left: 0; top: 0; width: 620px; height: 877px; transform-origin: 0 0; transform: scale(calc(148 * 3.7795 / 620)); color: var(--ink); }
.serie { position:absolute; top:30px; left:38px; right:38px; display:flex; justify-content:space-between; font-size:11.5px; font-weight:700; letter-spacing:.14em; color:#9AA7A0; }
.titulo { position:absolute; top:66px; left:36px; right:30px; font-weight:800; font-size:66px; line-height:.98; letter-spacing:-.035em; color:#F2F4F3; }
.titulo .b { color: var(--acc); }
.sub { position:absolute; top:214px; left:38px; font-size:15px; font-weight:500; color:#C9D1CC; }
.serie span, .titulo, .sub, .autor, .num { text-shadow: 0 0 6px #0D1117, 0 0 14px #0D1117, 0 0 24px #0D1117; }
.glow { position:absolute; left:90px; top:300px; width:460px; height:460px; border-radius:50%%; background: radial-gradient(circle, var(--glow) 0%%, transparent 65%%); }
.ticket { position:absolute; left:150px; top:var(--tktop); width:330px; background:#FBFAF5; color:#23262b; transform:rotate(var(--rot));
  padding:26px 24px 30px; font-size:12.4px; line-height:1.55; box-shadow: 0 24px 60px rgba(0,0,0,.6), 0 0 80px var(--glow);
  -webkit-mask: conic-gradient(from -45deg at bottom,#0000,#000 1deg 89deg,#0000 90deg) 50%%/14px 100%%,
                conic-gradient(from 135deg at top,#0000,#000 1deg 89deg,#0000 90deg) 50%%/14px 100%%;
  -webkit-mask-composite: source-in; mask-composite: intersect; }
.c { text-align:center } .tienda { font-size:21px; font-weight:800; letter-spacing:.02em }
.hr { border-top:1.5px dashed #9a9da2; margin:9px 0 }
.row { display:flex; justify-content:space-between; white-space:pre }
.ok { color: var(--okc); font-weight:800 } .tot { font-size:15px; font-weight:800 } .dim { color:#7a7f87 }
.bar { height:38px; margin:12px 18px 2px; background: repeating-linear-gradient(90deg,#23262b 0 2px,transparent 2px 4px,#23262b 4px 7px,transparent 7px 9px,#23262b 9px 10px,transparent 10px 13px) }
.sello { position:absolute; left:var(--sx); top:var(--sy); transform:rotate(var(--srot)); z-index:5; border:3.5px solid var(--sello); color:var(--sello);
  font-weight:800; font-size:16px; padding:5px 11px; border-radius:6px; letter-spacing:.06em; opacity:.95; text-align:center; line-height:1.15; background:#FBFAF5 }
.sello small { display:block; font-size:10px; letter-spacing:.12em }
.autor { position:absolute; left:38px; bottom:34px; font-size:22px; font-weight:800; color:#F2F4F3 }
.autor small { display:block; font-size:11.5px; font-weight:500; color:#9AA7A0; letter-spacing:.04em; margin-top:3px }
.num { position:absolute; right:34px; bottom:26px; font-size:86px; font-weight:800; color: var(--acc); line-height:1 }
/* Contratapa */
.ct { position:absolute; inset: 0; padding: 16mm 14mm 14mm 14mm; color:#F2F4F3; display:flex; flex-direction:column; }
.ct .bloque { background: rgba(13,17,23,.94); padding: 4mm; margin: -4mm; border-radius: 1mm; }
.ct .band { font-size: 2.3mm; font-weight:700; letter-spacing:.14em; color:#C9D1CC; }
.ct .blurb { margin-top: 8mm; font-size: 3.6mm; line-height: 1.55; font-family: Inter, "DejaVu Sans", sans-serif; }
.ct .h { margin-top: 7mm; font-size: 2.4mm; font-weight:700; letter-spacing:.14em; color: var(--acc); }
.ct ul { list-style: none; margin-top: 2.5mm; font-size: 3.05mm; line-height: 1.5; font-family: Inter, "DejaVu Sans", sans-serif; }
.ct li { padding-left: 5mm; text-indent: -5mm; margin-bottom: 1.2mm; }
.ct li b { color: var(--acc); }
.ct .esp { flex: 1; }
.ct .pie { display:flex; justify-content:space-between; align-items:flex-end; border-top: 0.25mm dashed #3A4048; padding-top: 4mm; }
.ct .serie2 { font-size: 2.4mm; color:#9AA7A0; line-height:1.6; }
.ct .nom { font-size: 4mm; font-weight:800; margin-top: 2mm; }
.ct .qr { display:flex; flex-direction:column; align-items:center; gap: 1.5mm; }
.ct .qr img { width: 22mm; height: 22mm; border-radius: 1mm; }
.ct .qr span { font-size: 2mm; color:#9AA7A0; }
.ct .vol { font-size: 14mm; font-weight:800; color: var(--acc); line-height: 1; }
"""

def generar(lib):
    d = LIBROS[lib]
    meta = yaml.safe_load(open(f"{REPO}/{lib}/_quarto.yml", encoding="utf-8"))
    cp = meta["contraportada"]
    W = 2 * SANGRADO + 2 * W_PANEL + LOMO
    H = 2 * SANGRADO + H_PANEL
    css = CSS % dict(W=W, H=H, S=SANGRADO, L=LOMO, LF=min(3.4, LOMO * 0.55))
    vars_ = (f"--acc:{d['acento']};--okc:{d['ok']};--codec:{d['codec']};--glow:{d['glow']};--rot:{d['rot']};"
             f"--tktop:{'262px' if lib=='libro1' else '270px'};--sello:{d['sello']};--sx:{d['sx']};--sy:{d['sy']};--srot:{d['srot']}")
    cod = codigo(f"{REPO}/{lib}/{d['codigo']}", 140)
    cod_frente = codigo(f"{REPO}/{lib}/{d['codigo']}", 80)
    puntos = "".join(f"<li><b>✓</b> {html.escape(p)}</li>" for p in cp["puntos"])
    qr = qr_data("https://ignaciozdev7.github.io/aprender-haciendo/")
    doc = f"""<!doctype html><html><head><meta charset="utf-8"><style>:root{{{vars_}}}{css}</style></head><body>
<div class="fondo">{cod}\n{cod}</div>
<div class="panel contra"><div class="ct">
  <div class="bloque">
  <div class="band">SERIE APRENDER HACIENDO · VOLUMEN {d['vol']}</div>
  <div class="blurb">{html.escape(cp['texto'])}</div>
  <div class="h">EN ESTE LIBRO</div>
  <ul>{puntos}</ul>
  </div>
  <div class="esp"></div>
  <div class="pie bloque">
    <div><div class="serie2">VOLUMEN 1 · Programar desde cero<br>VOLUMEN 2 · Del programa al producto</div><div class="nom">Ignacio Zarate</div></div>
    <div class="qr"><img src="{qr}" alt=""><span>Versión web y código</span></div>
    <div class="vol">{d['vol']}</div>
  </div>
</div></div>
<div class="lomo"><div class="txt"><b>{d['vol']}</b>&#160;&#160;{d['titulo_lomo']}&#160;&#160;·&#160;&#160;IGNACIO ZARATE</div></div>
<div class="panel frente" style="overflow:hidden"><div class="escala">
  <div class="fondo f2">{cod_frente}</div>
  <div class="glow"></div>
  <div class="serie"><span>SERIE APRENDER HACIENDO</span><span>VOLUMEN {d['vol']}</span></div>
  <div class="titulo">{d['titulo']}</div><div class="sub">{d['sub']}</div>
  <div class="ticket">{d['ticket']}</div><div class="sello">{d['sello_txt']}</div>
  <div class="autor">Ignacio Zarate<small>{d['autor_sub']}</small></div><div class="num">{d['vol']}</div>
</div></div>
</body></html>"""
    open(f"{OUT}/tapa-{lib}.html", "w", encoding="utf-8").write(doc)
    return W, H

if __name__ == "__main__":
    for lib in LIBROS:
        print(lib, *generar(lib))
