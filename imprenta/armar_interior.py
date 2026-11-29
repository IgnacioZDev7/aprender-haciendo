"""Arma el interior para imprenta: portadilla + páginas 2 a N-1 del PDF con sangrado.

Uso: python3 armar_interior.py <pdf_con_sangrado> <portadilla.pdf> <salida.pdf>
El PDF con sangrado se genera con: quarto render libroN --to typst -M imprenta:true
"""
import sys
from pypdf import PdfReader, PdfWriter

raw, portadilla, salida = sys.argv[1:4]
r = PdfReader(raw)
W, H = r.pages[1].mediabox.width, r.pages[1].mediabox.height
tp = PdfReader(portadilla).pages[0]
tp.scale_to(float(W), float(H))
w = PdfWriter()
w.add_page(tp)
for p in r.pages[1:-1]:  # sin portada ni contraportada: van en la tapa
    w.add_page(p)
if len(w.pages) % 2:
    w.add_blank_page(width=W, height=H)
w.write(salida)
print(salida, len(w.pages), "páginas")
