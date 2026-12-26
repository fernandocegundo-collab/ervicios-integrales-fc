# Servicios Integrales y Mantenimiento FC — sitio web

El sitio público ahora vive en <https://sitio-servicios-integrales-fc.vercel.app> (repositorio `sitio-servicios-integrales-fc`). Este repositorio conserva el **Panel FC** y redirige las direcciones anteriores al sitio nuevo.

No muevas `panel.html`: sus registros se guardan en el navegador para esta dirección.

## Páginas

| Página | Archivo | Para qué sirve |
|---|---|---|
| Inicio | `index.html` | Redirige al sitio nuevo. |
| Calculadora | `Calculadora.html` | Redirige a la calculadora nueva y conserva enlaces como `?servicio=tinaco`. |
| Panel FC | `panel.html` | Herramienta interna de Fernando para registrar servicios, ver estadísticas, exportar/importar respaldos y sincronizar con Google Sheets. |
| Guía de Sheets | `apps-script/LEEME.md` | Instrucciones para conectar el panel con una hoja de cálculo. |

## Direcciones publicadas

- Sitio (redirige): <https://fernandocegundo-collab.github.io/ervicios-integrales-fc/>
- Panel FC: <https://fernandocegundo-collab.github.io/ervicios-integrales-fc/panel.html>
- Calculadora (redirige): <https://fernandocegundo-collab.github.io/ervicios-integrales-fc/Calculadora.html>

La publicación se hace desde **Settings → Pages**, rama `main`, carpeta `/ (root)`.

## Datos del negocio

- **Nombre:** Servicios Integrales y Mantenimiento FC
- **Zona:** Cancún, Quintana Roo
- **Desde:** 2020
- **WhatsApp:** 998 844 4299 (país +52)
- **Facebook:** <https://www.facebook.com/profile.php?id=100085943508404>

## Precios de la calculadora

Se cambian en `calculadora.html` del repositorio `sitio-servicios-integrales-fc`.

## Panel FC y Google Sheets

El panel funciona solo con el almacenamiento del navegador. Para sincronizar entre dispositivos, sigue [`apps-script/LEEME.md`](apps-script/LEEME.md).

No subas a GitHub una clave real de Google Sheets. En `apps-script/Code.gs` la clave queda como ejemplo (`CAMBIA-ESTA-CLAVE`).

## Recursos

- `assets/logo-fc.png`: emblema circular con fondo transparente.
- `assets/favicon.png` y `assets/apple-touch-icon.png`: íconos para el navegador y el celular.
- `assets/og-fc.jpg`: imagen para compartir el sitio en redes (1200 × 630).
