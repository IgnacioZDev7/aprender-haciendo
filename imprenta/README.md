# Archivos para imprenta

Medidas: A5 (148 × 210 mm) con 3 mm de sangrado por lado. Interior: 154 × 216 mm por página.
Tapa completa (contratapa + lomo + portada): 308 × 216 mm con lomo de 6 mm. El lomo depende del papel: confírmalo con la imprenta y vuelve a generar la tapa con el ancho correcto.

1. Interior con sangrado: `quarto render libro1 --to typst -M imprenta:true` (igual para libro2).
2. Portadillas: `python3 imprenta/portadilla.py <carpeta>` y `node imprenta/portadilla-pdf.js <carpeta>`.
3. Interior final: `python3 imprenta/armar_interior.py <pdf_con_sangrado> <portadilla.pdf> <salida.pdf>`.
4. Tapas: `python3 imprenta/tapa.py . <carpeta> <lomo_mm>` y `node imprenta/tapa-pdf.js <carpeta> <ancho_total_mm>`.

Requisitos: Python con `pypdf`, `qrcode`, `pyyaml`; Node con Playwright; tipografía JetBrains Mono instalada.
