# Publicación semanal de Instagram (automática)

Cada **viernes entre las 5 y las 6 a.m. (hora de Cancún)** este script:

1. Elige el tema de la semana. Se alterna: una semana **publicidad de un servicio**, la siguiente un **tip / dato útil**.
2. Le pide a **Gemini** el texto, los hashtags y la imagen (vertical 4:5, el formato de Instagram).
3. Te manda un **correo** con la imagen adjunta y el texto listo para copiar y pegar.

Tú solo abres el correo en el celular, guardas la imagen, la subes a Instagram y pegas el texto.
**Revisa siempre el texto antes de publicar**: lo escribe una IA.

Se configura **una sola vez** y toma unos 15 minutos.

---

## 1. Sacar tu clave de Gemini (gratis)

1. Entra a <https://aistudio.google.com/apikey> con tu cuenta de Google.
2. Acepta los términos si te los pide.
3. Presiona **Crear clave de API** (*Create API key*) y elige crearla en un proyecto nuevo.
4. Copia la clave (empieza con `AIza…`). **No la compartas, no la mandes por chat y no la subas a GitHub.**

> **Sobre la imagen:** el texto sale gratis con el plan gratuito. Para que Gemini **genere imágenes por API**, Google
> normalmente pide activar la facturación en ese proyecto (en AI Studio: **Configurar facturación**). Cuesta
> unos pocos centavos de dólar por imagen, o sea, centavos al mes con una imagen por semana. Revisa el precio actual en
> <https://ai.google.dev/pricing>.
> Si no activas la facturación, igual te llega el correo cada viernes con el texto y el **prompt de la imagen**,
> para que la crees tú en la app de Gemini.

## 2. Crear el proyecto de Apps Script

1. Entra a <https://script.google.com> con la **misma cuenta donde quieres recibir el correo**.
2. Presiona **Nuevo proyecto**. Arriba a la izquierda, cámbiale el nombre a **Instagram semanal FC**.
3. Borra todo lo que aparece en el editor y pega el contenido de [`Codigo.gs`](Codigo.gs). Guarda (Ctrl + S).
4. Ve a **Configuración del proyecto** (el engrane ⚙ a la izquierda):
   - Marca **Mostrar el archivo de manifiesto "appsscript.json" en el editor**.
   - Abajo, en **Zona horaria**, elige **(GMT-05:00) Cancún**.
5. Regresa al **Editor** (`< >`), abre `appsscript.json`, borra lo que tiene y pega el contenido de
   [`appsscript.json`](appsscript.json). Guarda.

## 3. Guardar la clave de Gemini

1. En **Configuración del proyecto** ⚙, baja hasta **Propiedades del script** → **Agregar propiedad del script**.
2. Propiedad: `GEMINI_API_KEY` — Valor: tu clave `AIza…`.
3. Presiona **Guardar propiedades de script**.

Así la clave queda guardada en tu cuenta y no dentro del código.

## 4. Probar

1. En el **Editor**, arriba, elige la función **probarAhora** y presiona **Ejecutar**.
2. La primera vez Google pide permisos: **Revisar permisos** → tu cuenta.
   - Si sale "Google no ha verificado esta aplicación": **Configuración avanzada → Ir a Instagram semanal FC (no seguro)**.
     Es normal: el script es tuyo.
   - Los permisos son para conectarse a Gemini, mandarte el correo y programar el envío de los viernes.
3. En 1 o 2 minutos te llega un correo **"📸 Instagram del viernes…"**.

> La prueba también cuenta como una publicación de la rotación: el primer viernes sale el siguiente tema.

## 5. Dejarlo programado

1. Elige la función **instalarDisparador** y presiona **Ejecutar**.
2. Para confirmarlo, abre **Activadores** (el reloj ⏰ a la izquierda): debe aparecer `generarPublicacionSemanal`, semanal, viernes, de 5 a 6 a. m.

Listo. A partir de ahora corre solo, aunque tu compu esté apagada.

---

## Cambiar cosas

Todo está al inicio de `Codigo.gs`:

| Qué | Dónde |
|---|---|
| Hora del envío | `HORA_ENVIO` (luego vuelve a ejecutar **instalarDisparador**) |
| Mandar el correo a otra dirección | `CORREO_DESTINO` |
| Servicios que se anuncian | lista `SERVICIOS` |
| Temas de los tips | lista `TIPS` |
| WhatsApp, público, diferenciadores | `NEGOCIO` |

Para **detener** la automatización: ejecuta **quitarDisparador**.

## Si algo falla

Si algo sale mal un viernes, te llega un correo **"⚠️ No se pudo generar la publicación…"** con el motivo.

- **`Falta guardar GEMINI_API_KEY`** → repite el paso 3.
- **Error 400 / 403 con "API key"** → la clave está mal copiada o la borraste. Crea otra y reemplázala en el paso 3.
- **Error 404 "model not found"** → Google cambió el nombre del modelo. Revisa los nombres actuales en
  <https://ai.google.dev/gemini-api/docs/models> y actualiza `MODELO_TEXTO` o `MODELO_IMAGEN`.
- **El correo llega sin imagen (error 429 o "billing")** → falta activar la facturación para imágenes (ver la nota del paso 1)
  o se acabó la cuota de ese día. Mientras, usa el prompt que viene en el correo.
