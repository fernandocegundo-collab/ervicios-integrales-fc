# Conectar el Panel FC con Google Sheets

Con esto, los servicios que registres en el panel se guardan en una hoja de Google Sheets.
Así los ves igual en la PC y en el celular, y puedes abrir la hoja para revisarlos o corregirlos a mano.

Se hace **una sola vez** y toma unos 10 minutos.

---

## 1. Crear la hoja

1. Entra a Google con tu cuenta del negocio y abre <https://sheets.new>.
2. Ponle de nombre **Panel FC – Servicios**.

No hace falta escribir nada en la hoja. La primera vez que el panel se conecte, el script crea la pestaña **Servicios** con sus encabezados.

## 2. Pegar el script

1. En la hoja, ve a **Extensiones → Apps Script**.
2. Borra todo lo que aparece en el editor y pega el contenido de [`Code.gs`](Code.gs).
3. Busca esta línea casi al inicio:

   ```js
   const CLAVE = 'CAMBIA-ESTA-CLAVE';
   ```

   Cambia `CAMBIA-ESTA-CLAVE` por una clave tuya. Usa varias palabras, por ejemplo `tinaco-azul-cancun-2027`.
   **Anótala**, porque la vas a escribir en el panel. No la compartas ni la subas a GitHub.
4. Guarda con el ícono del disquete (o con Ctrl + S).

## 3. Publicar el script como aplicación web

1. Arriba a la derecha, presiona **Implementar → Nueva implementación**.
2. En el engrane ⚙ de "Seleccionar tipo", elige **Aplicación web**.
3. Llena así:
   - **Ejecutar como:** Yo (tu correo)
   - **Quién tiene acceso:** Cualquier usuario
4. Presiona **Implementar** y luego **Autorizar acceso**. Elige tu cuenta.
   - Si sale "Google no ha verificado esta aplicación", presiona **Configuración avanzada → Ir a … (no seguro)**.
     Es normal: el script es tuyo y solo trabaja con esta hoja.
5. Copia la **URL de la aplicación web**. Termina en `/exec`.

"Cualquier usuario" es necesario para que el panel pueda hablar con la hoja sin pedirte iniciar sesión cada vez.
La hoja está protegida por la **clave**: sin ella, el script no entrega ni guarda nada.

## 4. Conectar el panel

1. Abre el panel (`panel.html` en el sitio publicado) y presiona el botón **Google Sheets**.
2. Pega la URL y escribe la clave. Presiona **Conectar**.
3. Si en ese equipo ya tenías servicios capturados, el panel pregunta si quieres subirlos a la hoja.
   Elige **Cancelar** si solo son los datos de ejemplo.

Abajo de los botones debe aparecer **● Conectado a Google Sheets**.

Repite este paso en cada equipo donde uses el panel (PC, celular, el de un ayudante).

## 5. Abrir el panel desde el celular (GitHub Pages)

Para usar el panel en el celular necesita una dirección web. GitHub la da gratis:

1. En GitHub, entra a tu repositorio y ve a **Settings → Pages**.
2. En **Source** elige **Deploy from a branch**. En **Branch** elige `main` y carpeta `/ (root)`. Presiona **Save**.
3. En uno o dos minutos quedan disponibles estas direcciones:
   - Sitio público: <https://fernandocegundo-collab.github.io/ervicios-integrales-fc/>
   - Panel FC: <https://fernandocegundo-collab.github.io/ervicios-integrales-fc/panel.html>
   - Calculadora: <https://fernandocegundo-collab.github.io/ervicios-integrales-fc/Calculadora.html>
4. Abre el **Panel FC** en el celular, haz el paso 4 y, si quieres, usa "Agregar a pantalla de inicio".

El sitio y la calculadora son públicos, pero **el panel no muestra tus datos**: la URL del script y la clave se guardan solo en cada equipo que conectas.

---

## Cómo funciona

- Cada servicio que registras se sube a la hoja al momento.
- Sin internet, el panel lo guarda en el equipo y lo sube solo cuando regresa la conexión (también puedes presionar **Sincronizar ahora**).
- Si corriges o borras una fila directamente en la hoja, el panel lo refleja la próxima vez que sincroniza.
- Si agregas filas a mano en la hoja, llena Fecha (`AAAA-MM-DD`), Hora (número de 0 a 23), Servicio, Cliente y Monto. El script les pone un ID solo.
- Los respaldos semanales siguen funcionando igual. La hoja no los sustituye: es bueno tener las dos cosas.

## Si cambias el script después

Usa **Implementar → Administrar implementaciones → ✏ Editar → Versión: Nueva versión → Implementar**.
Así la URL sigue siendo la misma y no tienes que reconectar los equipos.

## Problemas comunes

| Mensaje en el panel | Qué hacer |
|---|---|
| Clave incorrecta | La clave del panel no coincide con la de `Code.gs`. Revisa mayúsculas y espacios. |
| Falta configurar la CLAVE en el script | Cambiaste el código pero no la línea `CLAVE`, o no guardaste antes de implementar. |
| La dirección no responde como el script del Panel FC | La URL no es la de `/exec`, o en "Quién tiene acceso" no quedó "Cualquier usuario". |
| Sin conexión con la hoja | No hay internet. Los servicios quedan guardados y se suben solos después. |
