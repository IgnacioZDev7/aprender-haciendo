import sys
OUT=sys.argv[1]
L={"libro1":("Programar","desde cero","Lógica y Python con retos guiados","#1E8C55","1"),
   "libro2":("Del programa","al producto","Desarrollo de software paso a paso","#A8650A","2")}
for lib,(t1,t2,sub,col,vol) in L.items():
    open(f"{OUT}/portadilla-{lib}.html","w").write(f"""<!doctype html><html><head><meta charset="utf-8"><style>
@page{{margin:0;size:154mm 216mm}}*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:154mm;height:216mm}}
body{{background:#FBFAF5;font-family:"JetBrains Mono",monospace;color:#1C2128;position:relative;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.s{{position:absolute;left:21mm;top:24mm;font-size:2.6mm;font-weight:700;letter-spacing:.14em;color:#6B7280}}
.t{{position:absolute;left:21mm;top:70mm;font-size:11mm;font-weight:800;line-height:1.02;letter-spacing:-.03em}}
.t b{{color:{col}}}
.u{{position:absolute;left:21mm;top:98mm;font-size:3.6mm;color:#4A525C}}
.l{{position:absolute;left:21mm;top:108mm;width:24mm;border-top:.6mm solid {col}}}
.a{{position:absolute;left:21mm;bottom:28mm;font-size:4.6mm;font-weight:800}}
.v{{position:absolute;right:21mm;bottom:24mm;font-size:16mm;font-weight:800;color:{col};line-height:1}}
</style></head><body>
<div class="s">SERIE APRENDER HACIENDO · VOLUMEN {vol}</div>
<div class="t">{t1}<br><b>{t2}_</b></div><div class="u">{sub}</div><div class="l"></div>
<div class="a">Ignacio Zarate</div><div class="v">{vol}</div></body></html>""")
