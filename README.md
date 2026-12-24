# Servicios Integrales y Mantenimiento FC — sitio web

Sitio oficial de **Servicios Integrales y Mantenimiento FC**, mantenimiento residencial para casas, condominios e inmobiliarias en Cancún, Quintana Roo. Desde 2020.

Es un sitio estático (HTML, CSS y JavaScript, sin instalación ni compilación) publicado con GitHub Pages.

## Páginas

| Página | Archivo | Para qué sirve |
|---|---|---|
| Inicio | `index.html` | Página pública: servicios, precios estimados, proceso, preguntas frecuentes y contacto por WhatsApp. |
| Calculadora | `Calculadora.html` | Cotizador con precios estimados. El botón de WhatsApp envía el detalle de la cotización. Acepta enlaces directos como `Calculadora.html?servicio=tinaco`. |
| Panel FC | `panel.html` | Herramienta interna de Fernando para registrar servicios, ver estadísticas, exportar/importar respaldos y sincronizar con Google Sheets. |
| Guía de Sheets | `apps-script/LEEME.md` | Instrucciones para conectar el panel con una hoja de cálculo. |

## Direcciones publicadas

- Sitio: <https://fernandocegundo-collab.github.io/ervicios-integrales-fc/>
- Panel FC: <https://fernandocegundo-collab.github.io/ervicios-integrales-fc/panel.html>
- Calculadora: <https://fernandocegundo-collab.github.io/ervicios-integrales-fc/Calculadora.html>

La publicación se hace desde **Settings → Pages**, rama `main`, carpeta `/ (root)`.

## Datos del negocio

- **Nombre:** Servicios Integrales y Mantenimiento FC
- **Zona:** Cancún, Quintana Roo
- **Desde:** 2020
- **WhatsApp:** 998 844 4299 (país +52)
- **Facebook:** <https://www.facebook.com/profile.php?id=100085943508404>

## Precios de la calculadora

Los precios y servicios viven en el objeto `SERVICIOS` dentro de `Calculadora.html`, y los textos de referencia de la página de inicio están en `index.html`. Si cambias un precio, revisa también las tarjetas de servicios de la página de inicio para mantenerlos iguales.

Los precios que muestra la calculadora son **estimados**; el precio final se confirma antes de iniciar el trabajo.

## Panel FC y Google Sheets

El panel funciona solo con el almacenamiento del navegador. Para sincronizar entre dispositivos, sigue [`apps-script/LEEME.md`](apps-script/LEEME.md).

No subas a GitHub una clave real de Google Sheets. En `apps-script/Code.gs` la clave queda como ejemplo (`CAMBIA-ESTA-CLAVE`).

## Recursos

- `assets/logo-fc.png`: emblema circular con fondo transparente.
- `assets/favicon.png` y `assets/apple-touch-icon.png`: íconos para el navegador y el celular.
- `assets/og-fc.jpg`: imagen para compartir el sitio en redes (1200 × 630).
