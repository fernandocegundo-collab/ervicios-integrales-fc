"""Genera la tarjeta de presentación de Servicios Integrales y Mantenimiento FC.

Salida (en esta misma carpeta):
  tarjeta_FC.pdf          frente y reverso, 9 x 5 cm, con 3 mm de sangrado y marcas de corte (para imprenta)
  tarjeta_FC_hoja.pdf     10 tarjetas por hoja carta, frente (pág. 1) y reverso (pág. 2), para imprimir en casa
  tarjeta_FC_frente.png / tarjeta_FC_reverso.png   para compartir por WhatsApp

Uso:  python3 hacer_tarjeta.py
"""
import io
import os

import qrcode
from qrcode.image.pil import PilImage
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

# ------------------------------------------------------------------ datos
NOMBRE_1 = "SERVICIOS INTEGRALES"
NOMBRE_2 = "Y MANTENIMIENTO FC"
LEMA = "Mantenimiento residencial, condominios e inmobiliarias"
WHATSAPP = "998 844 4299"
CIUDAD = "Cancún, Quintana Roo"
FACEBOOK = "https://www.facebook.com/profile.php?id=100085943508404"
SERVICIOS = [
    "Lavado y desinfección de tinacos y cisternas",
    "Plomería y limpieza de tuberías",
    "Pintura e impermeabilización",
    "Bombas, presurizadoras y boilers",
    "Mantenimiento preventivo y planes mensuales",
]

# ------------------------------------------------------------------ estilo
NAVY = HexColor("#0B2A5B")   # mismo azul del anillo del logo del sitio web
MID = HexColor("#2F6FDB")
INK = HexColor("#0B2A5B")
GRIS = HexColor("#5B6578")

W, H = 90 * mm, 50 * mm      # tamaño estándar en México
BLEED = 3 * mm
BASE = os.path.dirname(os.path.abspath(__file__))
LOGO = ImageReader(os.path.join(BASE, "logo.png"))


def qr_imagen():
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=20, border=0)
    q.add_data(FACEBOOK)
    q.make(fit=True)
    img = q.make_image(image_factory=PilImage, fill_color="#0B2A5B", back_color="white")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return ImageReader(buf)


QR = qr_imagen()


def frente(c, ox, oy, bleed):
    # fondo blanco (con sangrado)
    c.setFillColor(white)
    c.rect(ox - bleed, oy - bleed, W + 2 * bleed, H + 2 * bleed, stroke=0, fill=1)

    # franja inferior azul
    banda = 12 * mm
    c.setFillColor(NAVY)
    c.rect(ox - bleed, oy - bleed, W + 2 * bleed, banda + bleed, stroke=0, fill=1)
    c.setFillColor(MID)
    c.rect(ox - bleed, oy + banda, W + 2 * bleed, 0.9 * mm, stroke=0, fill=1)

    # logo
    lw = 30 * mm
    c.drawImage(LOGO, ox + 4.5 * mm, oy + banda + 4.2 * mm, lw, lw, mask="auto")

    # nombre
    tx = ox + 38 * mm
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 10.2)
    c.drawString(tx, oy + 39 * mm, NOMBRE_1)
    c.drawString(tx, oy + 34.6 * mm, NOMBRE_2)
    c.setStrokeColor(MID)
    c.setLineWidth(1.1)
    c.line(tx, oy + 31.6 * mm, tx + 14 * mm, oy + 31.6 * mm)
    c.setFillColor(GRIS)
    c.setFont("Helvetica", 6.6)
    c.drawString(tx, oy + 27.4 * mm, "Mantenimiento residencial,")
    c.drawString(tx, oy + 24.4 * mm, "condominios e inmobiliarias")
    c.setFillColor(MID)
    c.setFont("Helvetica-Bold", 7.4)
    c.drawString(tx, oy + 19 * mm, "Cotiza sin costo")

    # datos en la franja
    c.setFillColor(white)
    c.setFont("Helvetica", 6.2)
    c.drawString(ox + 5 * mm, oy + 7.3 * mm, "WhatsApp")
    c.setFont("Helvetica-Bold", 11.5)
    c.drawString(ox + 5 * mm, oy + 2.9 * mm, WHATSAPP)
    c.setFont("Helvetica", 6.6)
    c.drawRightString(ox + W - 5 * mm, oy + 7.3 * mm, CIUDAD)
    c.setFont("Helvetica-Bold", 6.6)
    c.drawRightString(ox + W - 5 * mm, oy + 3.4 * mm, "Facebook: QR al reverso")


def reverso(c, ox, oy, bleed):
    c.setFillColor(NAVY)
    c.rect(ox - bleed, oy - bleed, W + 2 * bleed, H + 2 * bleed, stroke=0, fill=1)

    # tarjeta blanca con el QR
    q = 27 * mm
    pad = 3.2 * mm
    qx = ox + W - q - pad - 5 * mm
    qy = oy + 11.5 * mm
    c.setFillColor(white)
    c.roundRect(qx - pad, qy - pad, q + 2 * pad, q + 2 * pad, 2 * mm, stroke=0, fill=1)
    c.drawImage(QR, qx, qy, q, q)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 7)
    c.drawCentredString(qx + q / 2, oy + 5.2 * mm, "Escanea y síguenos")
    c.setFont("Helvetica", 6)
    c.drawCentredString(qx + q / 2, oy + 2.4 * mm, "en Facebook")

    # servicios
    x = ox + 5 * mm
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 8.6)
    c.drawString(x, oy + H - 8.5 * mm, "NUESTROS SERVICIOS")
    c.setFillColor(HexColor("#6FA8F0"))
    c.rect(x, oy + H - 10.6 * mm, 12 * mm, 0.7 * mm, stroke=0, fill=1)

    y = oy + H - 15.5 * mm
    for s in SERVICIOS:
        c.setFillColor(HexColor("#6FA8F0"))
        c.circle(x + 0.8 * mm, y + 0.85 * mm, 0.65 * mm, stroke=0, fill=1)
        c.setFillColor(white)
        c.setFont("Helvetica", 5.9)
        c.drawString(x + 2.8 * mm, y, s)
        y -= 4.6 * mm

    c.setFont("Helvetica-Bold", 7.2)
    c.drawString(x, oy + 3.4 * mm, "WhatsApp " + WHATSAPP)


def marcas_corte(c, ox, oy, largo=4 * mm, sep=1 * mm):
    c.setStrokeColor(HexColor("#000000"))
    c.setLineWidth(0.25)
    for x in (ox, ox + W):
        for y, d in ((oy, -1), (oy + H, 1)):
            c.line(x, y + d * (BLEED + sep), x, y + d * (BLEED + sep + largo))
    for y in (oy, oy + H):
        for x, d in ((ox, -1), (ox + W, 1)):
            c.line(x + d * (BLEED + sep), y, x + d * (BLEED + sep + largo), y)


def pdf_imprenta():
    m = BLEED + 6 * mm
    c = canvas.Canvas(os.path.join(BASE, "tarjeta_FC.pdf"), pagesize=(W + 2 * m, H + 2 * m))
    c.setTitle("Tarjeta de presentación - Servicios Integrales y Mantenimiento FC")
    for dibujo in (frente, reverso):
        dibujo(c, m, m, BLEED)
        # tapa lo que sobra del sangrado y pone las marcas
        c.setFillColor(white)
        tw, th = W + 2 * m, H + 2 * m
        c.rect(0, 0, tw, m - BLEED, stroke=0, fill=1)
        c.rect(0, th - m + BLEED, tw, m - BLEED, stroke=0, fill=1)
        c.rect(0, 0, m - BLEED, th, stroke=0, fill=1)
        c.rect(tw - m + BLEED, 0, m - BLEED, th, stroke=0, fill=1)
        marcas_corte(c, m, m)
        c.showPage()
    c.save()


def pdf_hoja():
    pw, ph = letter
    cols, filas = 2, 5
    mx = (pw - cols * W) / 2
    my = (ph - filas * H) / 2
    c = canvas.Canvas(os.path.join(BASE, "tarjeta_FC_hoja.pdf"), pagesize=letter)
    c.setTitle("Tarjetas FC - hoja carta (10 por hoja)")
    for pagina, dibujo in enumerate((frente, reverso)):
        for f in range(filas):
            for col in range(cols):
                # en el reverso se invierten las columnas para que coincida al voltear la hoja
                cc = col if pagina == 0 else cols - 1 - col
                ox, oy = mx + cc * W, my + f * H
                c.saveState()
                p = c.beginPath()
                p.rect(ox, oy, W, H)
                c.clipPath(p, stroke=0, fill=0)
                dibujo(c, ox, oy, 0)
                c.restoreState()
        # líneas de corte
        c.setStrokeColor(HexColor("#B0B0B0"))
        c.setLineWidth(0.3)
        c.setDash(2, 2)
        for i in range(cols + 1):
            c.line(mx + i * W, my - 6 * mm, mx + i * W, my + filas * H + 6 * mm)
        for i in range(filas + 1):
            c.line(mx - 6 * mm, my + i * H, mx + cols * W + 6 * mm, my + i * H)
        c.setDash()
        c.setFillColor(GRIS)
        c.setFont("Helvetica", 7)
        c.drawCentredString(pw / 2, 12, "Página 1: frente.  Página 2: reverso (imprime a doble cara, voltear por el lado largo).  Corta por las líneas punteadas.")
        c.showPage()
    c.save()


def pngs():
    import fitz  # PyMuPDF
    doc = fitz.open(os.path.join(BASE, "tarjeta_FC.pdf"))
    m = BLEED + 6 * mm
    for i, nombre in enumerate(("frente", "reverso")):
        pag = doc[i]
        clip = fitz.Rect(m, m, m + W, m + H)
        pag.get_pixmap(dpi=600, clip=clip).save(os.path.join(BASE, f"tarjeta_FC_{nombre}.png"))


if __name__ == "__main__":
    pdf_imprenta()
    pdf_hoja()
    try:
        pngs()
    except ImportError:
        print("Instala PyMuPDF (pip install pymupdf) para generar los PNG.")
    print("Listo.")
