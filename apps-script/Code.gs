/**
 * Panel FC — conexión con Google Sheets.
 *
 * Este script vive dentro de la hoja "Panel FC – Servicios" (Extensiones → Apps Script)
 * y se publica como aplicación web. El panel le envía los servicios nuevos y recibe
 * la lista completa de la hoja.
 *
 * ANTES DE PUBLICAR: cambia CLAVE por una clave propia (la misma que escribirás en el panel).
 * No subas tu clave real a GitHub.
 */
const CLAVE = 'CAMBIA-ESTA-CLAVE';

const HOJA = 'Servicios';
const COLUMNAS = ['ID', 'Fecha', 'Hora (0-23)', 'Servicio', 'Cliente', 'Monto (MXN)', 'Registrado'];

/** Abrir la URL en el navegador solo confirma que el script está publicado (no muestra datos). */
function doGet() {
  return responder({ ok: true, app: 'panel-fc', mensaje: 'El script del Panel FC está funcionando.' });
}

/**
 * Cuerpo esperado (JSON enviado como text/plain):
 *   { "clave": "...", "records": [ { id, date, hour, service, client, amount }, ... ] }
 * Agrega los registros cuyo ID todavía no está en la hoja y regresa todos los registros.
 */
function doPost(e) {
  let req;
  try {
    req = JSON.parse(e.postData.contents);
  } catch (err) {
    return responder({ ok: false, error: 'Solicitud inválida.' });
  }
  if (CLAVE === 'CAMBIA-ESTA-CLAVE') {
    return responder({ ok: false, error: 'Falta configurar la CLAVE en el script de la hoja.' });
  }
  if (!req || req.clave !== CLAVE) {
    return responder({ ok: false, error: 'Clave incorrecta.' });
  }

  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    const hoja = obtenerHoja();
    let registros = leer(hoja);
    const ids = new Set(registros.map(r => r.id));
    const nuevos = [];
    (Array.isArray(req.records) ? req.records : []).forEach(r => {
      const limpio = limpiar(r);
      if (limpio && !ids.has(limpio.id)) { ids.add(limpio.id); nuevos.push(limpio); }
    });
    if (nuevos.length) {
      const ahora = new Date();
      hoja.getRange(hoja.getLastRow() + 1, 1, nuevos.length, COLUMNAS.length)
        .setValues(nuevos.map(r => [r.id, r.date, r.hour, r.service, r.client, r.amount, ahora]));
      registros = registros.concat(nuevos);
    }
    return responder({ ok: true, agregados: nuevos.length, records: registros });
  } finally {
    lock.releaseLock();
  }
}

function obtenerHoja() {
  const libro = SpreadsheetApp.getActiveSpreadsheet();
  let hoja = libro.getSheetByName(HOJA);
  if (!hoja) hoja = libro.insertSheet(HOJA);
  if (hoja.getLastRow() === 0) {
    hoja.getRange(1, 1, 1, COLUMNAS.length).setValues([COLUMNAS]).setFontWeight('bold');
    hoja.setFrozenRows(1);
    hoja.getRange('A:B').setNumberFormat('@'); // ID y Fecha como texto
  }
  return hoja;
}

/** Lee todas las filas válidas. A las filas capturadas a mano sin ID les asigna uno. */
function leer(hoja) {
  const ultima = hoja.getLastRow();
  if (ultima < 2) return [];
  const rango = hoja.getRange(2, 1, ultima - 1, COLUMNAS.length);
  const valores = rango.getValues();
  const zona = Session.getScriptTimeZone();
  const salida = [];
  let cambios = false;
  valores.forEach(fila => {
    if (fila.slice(1, 6).every(v => v === '' || v === null)) return; // fila vacía
    if (!fila[0]) { fila[0] = Utilities.getUuid(); cambios = true; }
    const fecha = fila[1] instanceof Date ? Utilities.formatDate(fila[1], zona, 'yyyy-MM-dd') : fila[1];
    const r = limpiar({ id: fila[0], date: fecha, hour: fila[2], service: fila[3], client: fila[4], amount: fila[5] });
    if (r) salida.push(r);
  });
  if (cambios) hoja.getRange(2, 1, valores.length, 1).setValues(valores.map(f => [f[0]]));
  return salida;
}

function limpiar(r) {
  if (!r || typeof r !== 'object') return null;
  const id = String(r.id || '').trim().slice(0, 64);
  const date = String(r.date || '').trim();
  const hour = Number(r.hour);
  const amount = Number(r.amount);
  const service = String(r.service || '').trim().slice(0, 80);
  const client = String(r.client || '').trim().slice(0, 120);
  if (!id || !/^\d{4}-\d{2}-\d{2}$/.test(date)) return null;
  if (!Number.isInteger(hour) || hour < 0 || hour > 23) return null;
  if (!isFinite(amount) || amount < 0 || !service || !client) return null;
  return { id, date, hour, service, client, amount };
}

function responder(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
