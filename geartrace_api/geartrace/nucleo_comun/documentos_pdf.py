"""PDF imprimible con WeasyPrint (RNF-COM-01): HTML → bytes.

Infraestructura, no es una clase del diagrama. Lo usan generarPdf (FIN) y el PDF del pedido (ABA).
"""
from __future__ import annotations

from html import escape

ESTILO = """
@page { size: A4; margin: 18mm; }
body { font-family: Inter, "DejaVu Sans", sans-serif; font-size: 10.5pt; color: #0F172A; }
h1 { font-size: 16pt; margin: 0 0 4mm; }
.datos { margin-bottom: 6mm; } .datos div { margin: 1mm 0; }
table { width: 100%; border-collapse: collapse; }
th, td { border-bottom: 0.4pt solid #64748B; padding: 2mm; text-align: left; }
td.num, th.num { text-align: right; }
tfoot td { font-weight: bold; border-bottom: none; }
"""


def html_documento(titulo: str, datos: list[tuple[str, str]], columnas: list[str],
                   filas: list[list[str]], total: str) -> str:
    """Documento simple: título, pares etiqueta/valor, tabla y total. Escapa todo el texto."""
    cabecera = "".join(f"<div><strong>{escape(k)}:</strong> {escape(v)}</div>" for k, v in datos)
    ths = "".join(f'<th class="{"num" if i == len(columnas) - 1 else ""}">{escape(c)}</th>'
                  for i, c in enumerate(columnas))
    trs = "".join(
        "<tr>" + "".join(f'<td class="{"num" if i == len(fila) - 1 else ""}">{escape(v)}</td>'
                         for i, v in enumerate(fila)) + "</tr>"
        for fila in filas
    )
    return (f"<!DOCTYPE html><html lang='es'><head><meta charset='utf-8'><title>{escape(titulo)}</title>"
            f"<style>{ESTILO}</style></head><body><h1>{escape(titulo)}</h1>"
            f"<div class='datos'>{cabecera}</div><table><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody>"
            f"<tfoot><tr><td colspan='{len(columnas) - 1}'>Total</td><td class='num'>{escape(total)}</td></tr>"
            f"</tfoot></table></body></html>")


def generar_pdf(html: str) -> bytes:
    from weasyprint import HTML

    return HTML(string=html).write_pdf()
