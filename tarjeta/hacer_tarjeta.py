"""Genera la tarjeta de presentación de Servicios Integrales y Mantenimiento FC.

Arma tarjeta.html (frente y reverso, 9 x 5 cm, con las fuentes del sitio web)
y con el navegador (render.js, Playwright) exporta:
  tarjeta_FC.pdf          frente y reverso con 3 mm de sangrado y marcas de corte (para imprenta)
  tarjeta_FC_hoja.pdf     10 tarjetas por hoja carta, frente (pág. 1) y reverso (pág. 2), para imprimir en casa
  tarjeta_FC_frente.png / tarjeta_FC_reverso.png   para compartir por WhatsApp

Uso:  python3 hacer_tarjeta.py
"""
import io
import os
import subprocess

import qrcode
import qrcode.image.svg

# ------------------------------------------------------------------ datos
NOMBRE = "Fernando Ramos"
CARGO = "Socio fundador"
WHATSAPP = "998 844 4299"
WEB = "sitio-servicios-integrales-fc.vercel.app"
ZONA = "Cancún y Puerto Morelos, Q. Roo"
FACEBOOK = "https://www.facebook.com/profile.php?id=100085943508404"
SERVICIOS = [
    "Lavado y desinfección de tinacos y cisternas",
    "Plomería, bombas y presurizadoras",
    "Pintura e impermeabilización",
    "Calentadores, aire acondicionado y ventanas",
    "Planes de mantenimiento por contrato",
]

BASE = os.path.dirname(os.path.abspath(__file__))


def qr_svg():
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0)
    q.add_data(FACEBOOK)
    q.make(fit=True)
    img = q.make_image(image_factory=qrcode.image.svg.SvgPathImage)
    buf = io.BytesIO()
    img.save(buf)
    svg = buf.getvalue().decode()
    svg = svg[svg.index("<svg"):]
    # sin tamaño fijo, color del logo
    import re
    svg = re.sub(r'width="[^"]+" height="[^"]+"', 'width="100%" height="100%"', svg, count=1)
    return svg.replace('fill="#000000"', 'fill="#0B2A5B"')


ICONOS = {
    "tel": '<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/>',
    "web": '<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm6.9 6h-2.9a15.7 15.7 0 0 0-1.4-3.6A8 8 0 0 1 18.9 8zM12 4.04c.83 1.2 1.48 2.53 1.9 3.96h-3.8c.42-1.43 1.07-2.76 1.9-3.96zM4.26 14a8.2 8.2 0 0 1 0-4h3.38a16.5 16.5 0 0 0 0 4zm.82 2h2.95c.32 1.25.78 2.45 1.38 3.56A8 8 0 0 1 5.08 16zm2.95-8H5.08a8 8 0 0 1 4.33-3.56A15.7 15.7 0 0 0 8.03 8zM12 19.96A14 14 0 0 1 10.1 16h3.8A14 14 0 0 1 12 19.96zM14.34 14H9.66a14.7 14.7 0 0 1 0-4h4.68a14.7 14.7 0 0 1 0 4zm.25 5.56c.6-1.11 1.06-2.31 1.38-3.56h2.95a8 8 0 0 1-4.33 3.56zM16.36 14a16.5 16.5 0 0 0 0-4h3.38a8.2 8.2 0 0 1 0 4z"/>',
    "pin": '<path d="M12 2a7 7 0 0 0-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 0 0-7-7zm0 9.5a2.5 2.5 0 1 1 0-5 2.5 2.5 0 0 1 0 5z"/>',
    "ok": '<path d="M9 16.2 4.8 12l-1.4 1.4L9 19 21 7l-1.4-1.4z"/>',
}


def icono(nombre):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONOS[nombre]}</svg>'


def html():
    servicios = "".join(f"<li>{icono('ok')}<span>{s}</span></li>" for s in SERVICIOS)
    return f"""<!doctype html>
<html lang="es-MX"><head><meta charset="utf-8">
<title>Tarjeta de presentación - Servicios Integrales y Mantenimiento FC</title>
<style>
@font-face{{font-family:Montserrat;font-weight:600;src:url(fuentes/montserrat-latin-600-normal.woff2)}}
@font-face{{font-family:Montserrat;font-weight:700;src:url(fuentes/montserrat-latin-700-normal.woff2)}}
@font-face{{font-family:Montserrat;font-weight:800;src:url(fuentes/montserrat-latin-800-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:400;src:url(fuentes/inter-latin-400-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:500;src:url(fuentes/inter-latin-500-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:600;src:url(fuentes/inter-latin-600-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:700;src:url(fuentes/inter-latin-700-normal.woff2)}}
:root{{--navy:#0B2A5B;--navy-2:#123a7a;--blue:#2F6FDB;--sky:#6FA8F0;--ink:#1E2A3B;--mute:#5B6578;--line:#DCE3EE;--b:3mm}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#e9edf3}}
body{{font-family:Inter,sans-serif;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}}

/* La tarjeta mide 90 x 50 mm; --b es el sangrado que se agrega alrededor */
.card{{position:relative;width:calc(90mm + 2*var(--b));height:calc(50mm + 2*var(--b));overflow:hidden}}
.safe{{position:absolute;left:var(--b);top:var(--b);width:90mm;height:50mm}}

/* ---------- frente ---------- */
.front{{background:#fff}}
.front .logo{{position:absolute;left:4.6mm;top:6.2mm;width:33mm;height:33mm;border-radius:50%;
  box-shadow:0 .6mm 1.8mm rgba(11,42,91,.18)}}
.front .txt{{position:absolute;left:43mm;top:6mm;right:4.6mm}}
.eyebrow{{font:700 4.6pt/1 Montserrat;letter-spacing:.16em;text-transform:uppercase;color:var(--blue)}}
.front h1{{font:800 9.6pt/1.12 Montserrat;color:var(--navy);letter-spacing:-.005em}}
.front .tag{{font:400 5.7pt/1.35 Inter;color:var(--mute);margin-top:1.4mm}}
.persona{{margin:2.6mm 0 2.8mm;padding-left:1.8mm;border-left:.6mm solid var(--blue)}}
.persona b{{display:block;font:700 7pt/1.1 Montserrat;color:var(--navy)}}
.persona span{{display:block;font:600 4.6pt/1 Inter;color:var(--blue);text-transform:uppercase;letter-spacing:.14em;margin-top:.8mm}}
.contact{{list-style:none;display:grid;gap:1.35mm}}
.contact li{{display:flex;align-items:center;gap:1.6mm;font:500 5.6pt/1 Inter;color:var(--ink);white-space:nowrap}}
.contact .ic{{flex:none;width:3.6mm;height:3.6mm;border-radius:50%;background:var(--navy);display:grid;place-items:center}}
.contact .ic svg{{width:2.15mm;height:2.15mm;fill:#fff}}
.contact .wa b{{font:700 8.4pt/1 Montserrat;color:var(--navy);letter-spacing:.01em}}
.contact .wa small{{font:600 4.6pt/1 Inter;color:var(--mute);text-transform:uppercase;letter-spacing:.08em;margin-left:.6mm}}
.front .band{{position:absolute;left:0;right:0;bottom:0;height:calc(2.2mm + var(--b));
  background:linear-gradient(90deg,var(--navy) 0 62%,var(--blue) 62% 100%)}}

/* ---------- reverso ---------- */
.back{{background:radial-gradient(60mm 60mm at 18% 0%,#163f86 0%,transparent 70%),var(--navy);color:#fff}}
.back .rings{{position:absolute;right:-16mm;bottom:-22mm;width:60mm;height:60mm;border-radius:50%;
  border:1mm solid rgba(255,255,255,.05);box-shadow:0 0 0 5mm rgba(255,255,255,.025)}}
.back .left{{position:absolute;left:5mm;top:5.2mm;width:50mm}}
.back .eyebrow{{color:var(--sky)}}
.back h2{{font:700 8pt/1.15 Montserrat;margin-top:1.5mm;white-space:nowrap}}
.back ul.serv{{list-style:none;margin-top:2.8mm;display:grid;gap:1.05mm}}
.serv li{{display:flex;align-items:flex-start;gap:1.3mm;font:400 5.3pt/1.25 Inter;color:#E6EEFB}}
.serv svg{{flex:none;width:2.5mm;height:2.5mm;fill:var(--sky);margin-top:-.15mm}}
.chips{{position:absolute;left:5mm;bottom:4.4mm;display:flex;gap:1.2mm}}
.chip{{font:600 4.5pt/1 Inter;letter-spacing:.02em;padding:1mm 1.6mm;border-radius:5mm;
  border:.2mm solid rgba(111,168,240,.55);color:#fff;white-space:nowrap}}
.qr{{position:absolute;right:5mm;top:5.2mm;width:27.5mm;background:#fff;border-radius:2.4mm;
  padding:2.3mm 2.3mm 2mm;text-align:center;box-shadow:0 1mm 3mm rgba(0,0,0,.25)}}
.qr .code{{width:22.9mm;height:22.9mm}}
.qr b{{display:block;font:700 5.2pt/1 Montserrat;white-space:nowrap;color:var(--navy);margin-top:1.9mm}}
.qr span{{display:block;font:500 4.4pt/1 Inter;color:var(--mute);margin-top:.9mm}}
.back .wa{{position:absolute;right:5mm;bottom:3.6mm;width:27.5mm;text-align:center;font:700 6.4pt/1 Montserrat;letter-spacing:.02em}}
.back .wa small{{display:block;font:500 4.3pt/1 Inter;color:var(--sky);text-transform:uppercase;letter-spacing:.12em;margin-bottom:.8mm}}

/* ---------- modos de salida ---------- */
.pagina{{display:flex;gap:10mm;padding:10mm;flex-wrap:wrap}}
html:has(.imprenta),html:has(.carta),html:has(.imprenta) body,html:has(.carta) body{{background:#fff}}
.imprenta .hoja{{position:relative;width:calc(90mm + 2*var(--b) + 12mm);height:calc(50mm + 2*var(--b) + 12mm);
  padding:6mm;background:#fff;break-after:page}}
.crop{{position:absolute;background:#000}}
.carta{{--b:0mm}}
.carta .hoja{{width:215.9mm;height:279.4mm;background:#fff;position:relative;break-after:page;
  display:grid;grid-template-columns:repeat(2,90mm);grid-auto-rows:50mm;justify-content:center;align-content:center}}
.carta .hoja.rev{{direction:rtl}}
.carta .hoja > *{{direction:ltr}}
.carta .guias{{position:absolute;inset:0;pointer-events:none}}
.carta .nota{{position:absolute;bottom:7mm;left:0;right:0;text-align:center;font:400 7pt Inter;color:#777}}
@page{{margin:0}}
</style></head>
<body>
<template id="frente">
  <div class="card front"><div class="safe">
    <img class="logo" src="logo.png" alt="Logo de Servicios Integrales y Mantenimiento FC">
    <div class="txt">
      <h1>Servicios Integrales<br>y Mantenimiento FC</h1>
      <p class="tag">Casas, condominios, oficinas e inmobiliarias</p>
      <div class="persona"><b>{NOMBRE}</b><span>{CARGO}</span></div>
      <ul class="contact">
        <li class="wa"><span class="ic">{icono('tel')}</span><b>{WHATSAPP}</b><small>WhatsApp</small></li>
        <li><span class="ic">{icono('web')}</span>{WEB}</li>
        <li><span class="ic">{icono('pin')}</span>{ZONA}</li>
      </ul>
    </div>
  </div><div class="band"></div></div>
</template>
<template id="reverso">
  <div class="card back"><div class="rings"></div><div class="safe">
    <div class="left">
      <div class="eyebrow">Cotiza sin costo</div>
      <h2>Tu propiedad en buenas manos.</h2>
      <ul class="serv">{servicios}</ul>
    </div>
    <div class="chips"><span class="chip">Herramienta y auto propios</span><span class="chip">Precio claro</span></div>
    <div class="qr"><div class="code">{qr_svg()}</div><b>Síguenos en Facebook</b><span>Escanea con tu cámara</span></div>
    <div class="wa"><small>WhatsApp</small>{WHATSAPP}</div>
  </div></div>
</template>
<main id="out"></main>
<script>
const modo = new URLSearchParams(location.search).get('modo') || 'vista';
const out = document.getElementById('out');
const T = id => document.getElementById(id).content.firstElementChild.cloneNode(true);
if (modo === 'vista' || modo === 'png') {{
  out.className = 'pagina' + (modo === 'png' ? ' png' : '');
  if (modo === 'png') document.documentElement.style.setProperty('--b', '0mm');
  out.append(T('frente'), T('reverso'));
}} else if (modo === 'imprenta') {{
  out.className = 'imprenta';
  for (const id of ['frente', 'reverso']) {{
    const h = document.createElement('div'); h.className = 'hoja';
    h.append(T(id));
    // marcas de corte: fuera del sangrado, alineadas con el borde final
    const W = 'calc(90mm + 2*var(--b) + 12mm)', H = 'calc(50mm + 2*var(--b) + 12mm)';
    const xs = ['calc(6mm + var(--b))', 'calc(6mm + var(--b) + 90mm)'];
    const ys = ['calc(6mm + var(--b))', 'calc(6mm + var(--b) + 50mm)'];
    const m = s => {{ const d = document.createElement('i'); d.className = 'crop'; Object.assign(d.style, s); h.append(d); }};
    for (const x of xs) {{ m({{left: x, top: 0, width: '.25pt', height: '4.5mm'}}); m({{left: x, bottom: 0, width: '.25pt', height: '4.5mm'}}); }}
    for (const y of ys) {{ m({{top: y, left: 0, height: '.25pt', width: '4.5mm'}}); m({{top: y, right: 0, height: '.25pt', width: '4.5mm'}}); }}
    out.append(h);
  }}
}} else if (modo === 'carta') {{
  out.className = 'carta';
  for (const id of ['frente', 'reverso']) {{
    const h = document.createElement('div'); h.className = 'hoja' + (id === 'reverso' ? ' rev' : '');
    for (let i = 0; i < 10; i++) h.append(T(id));
    const g = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    g.setAttribute('class', 'guias'); g.setAttribute('viewBox', '0 0 215.9 279.4');
    const x0 = (215.9 - 180) / 2, y0 = (279.4 - 250) / 2;
    let s = '';
    for (let i = 0; i <= 2; i++) s += `<line x1="${{x0 + i*90}}" y1="${{y0 - 6}}" x2="${{x0 + i*90}}" y2="${{y0 + 256}}"/>`;
    for (let i = 0; i <= 5; i++) s += `<line x1="${{x0 - 6}}" y1="${{y0 + i*50}}" x2="${{x0 + 186}}" y2="${{y0 + i*50}}"/>`;
    g.innerHTML = `<g stroke="#9aa3ad" stroke-width=".2" stroke-dasharray="1.5 1.5">${{s}}</g>`;
    h.append(g);
    const n = document.createElement('div'); n.className = 'nota';
    n.textContent = id === 'frente'
      ? 'Página 1: frente. Imprime a doble cara (voltear por el lado largo) y corta por las líneas punteadas.'
      : 'Página 2: reverso.';
    h.append(n);
    out.append(h);
  }}
}}
</script>
</body></html>
"""


if __name__ == "__main__":
    with open(os.path.join(BASE, "tarjeta.html"), "w", encoding="utf-8") as f:
        f.write(html())
    subprocess.run(["node", os.path.join(BASE, "render.js")], check=True, cwd=BASE)
    print("Listo.")
