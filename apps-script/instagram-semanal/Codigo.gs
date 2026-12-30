/**
 * Publicación semanal de Instagram — Servicios Integrales y Mantenimiento FC.
 *
 * Cada viernes a las 5 a.m. (hora de Cancún):
 *   1. Elige el tema de la semana (se alterna: publicidad de un servicio / tip útil).
 *   2. Pide a Gemini el texto de la publicación y el prompt de la imagen.
 *   3. Pide a Gemini la imagen (vertical 4:5, formato de Instagram).
 *   4. Te manda un correo con la imagen adjunta y el texto listo para copiar.
 *
 * La clave de Gemini NO va en este archivo: se guarda en
 * Configuración del proyecto → Propiedades del script → GEMINI_API_KEY.
 * Instrucciones completas en LEEME.md.
 */

// ── Ajustes ──────────────────────────────────────────────────────────────────
const NEGOCIO = {
  nombre: 'Servicios Integrales y Mantenimiento FC',
  ciudad: 'Cancún, Quintana Roo',
  whatsapp: '998 844 4299',
  publico: 'dueños de casa, administradores de condominios, inmobiliarias, rentas vacacionales y oficinas',
  diferenciadores: 'trato directo, rapidez, herramienta y vehículo propios, cotización sin costo',
};

// Si Google cambia el nombre de los modelos, solo actualiza estas dos líneas.
const MODELO_TEXTO = 'gemini-2.5-flash';
const MODELO_IMAGEN = 'gemini-2.5-flash-image';

const HORA_ENVIO = 5; // 5 a.m., hora de Cancún

// Correo al que llega la publicación. Vacío = la cuenta dueña del script.
const CORREO_DESTINO = '';

// Servicios para las semanas de publicidad (tinacos y cisternas va primero y se repite más).
const SERVICIOS = [
  'lavado y desinfección de tinacos',
  'pintura de interiores y fachadas',
  'lavado y desinfección de cisternas',
  'impermeabilización de azoteas',
  'plomería y limpieza de tuberías',
  'lavado y desinfección de tinacos y cisternas para condominios',
  'mantenimiento e instalación de bombas y presurizadoras',
  'reparaciones eléctricas generales',
  'mantenimiento de calentadores (boiler)',
  'limpieza de ventanas y cristales',
  'mantenimiento preventivo para condominios e inmobiliarias',
];

// Temas para las semanas de tips / datos útiles.
const TIPS = [
  'cada cuánto lavar el tinaco y señales de que ya le toca',
  'cómo el salitre de Cancún daña fachadas, herrería y pintura, y cómo prevenirlo',
  'qué revisar en casa antes y durante la temporada de huracanes',
  'cómo detectar una fuga de agua escondida en casa',
  'por qué impermeabilizar antes de la temporada de lluvias',
  'cuidados de la bomba de agua y la presurizadora para que duren más',
  'cómo ahorrar agua en casa y en condominios',
  'señales de que la instalación eléctrica necesita revisión',
  'cómo cuidar la cisterna para tener agua limpia',
  'mantenimiento preventivo vs. correctivo: por qué sale más barato prevenir',
  'cuidados del boiler o calentador de agua',
  'checklist de mantenimiento para rentas vacacionales entre huéspedes',
];

// ── Funciones que usas tú ────────────────────────────────────────────────────

/** Ejecútala UNA vez para dejar programado el envío de cada viernes. */
function instalarDisparador() {
  quitarDisparador();
  ScriptApp.newTrigger('generarPublicacionSemanal')
    .timeBased()
    .onWeekDay(ScriptApp.WeekDay.FRIDAY)
    .atHour(HORA_ENVIO)
    .inTimezone('America/Cancun')
    .create();
  Logger.log('Listo: cada viernes entre las ' + HORA_ENVIO + ' y las ' + (HORA_ENVIO + 1) + ' a.m. (hora de Cancún).');
}

/** Detiene la automatización. */
function quitarDisparador() {
  ScriptApp.getProjectTriggers()
    .filter(t => t.getHandlerFunction() === 'generarPublicacionSemanal')
    .forEach(t => ScriptApp.deleteTrigger(t));
}

/** Genera y manda una publicación en este momento (para probar). */
function probarAhora() {
  generarPublicacionSemanal();
}

// ── Proceso principal ────────────────────────────────────────────────────────

function generarPublicacionSemanal() {
  const destino = CORREO_DESTINO || Session.getEffectiveUser().getEmail();
  const fecha = Utilities.formatDate(new Date(), 'America/Cancun', 'dd/MM/yyyy');
  try {
    const clave = PropertiesService.getScriptProperties().getProperty('GEMINI_API_KEY');
    if (!clave) throw new Error('Falta guardar GEMINI_API_KEY en las Propiedades del script (ver LEEME.md).');

    const tema = siguienteTema();
    const post = pedirTexto(clave, tema);

    let imagen = null;
    let errorImagen = '';
    try {
      imagen = pedirImagen(clave, post.prompt_imagen);
    } catch (e) {
      errorImagen = e.message;
    }

    enviarCorreo(destino, fecha, tema, post, imagen, errorImagen);
    recordarTitulo(post.titulo);
  } catch (e) {
    MailApp.sendEmail(destino, '⚠️ No se pudo generar la publicación de Instagram (' + fecha + ')',
      'La automatización de los viernes falló con este error:\n\n' + e.message +
      '\n\nRevisa la sección "Si algo falla" del LEEME.md.');
    throw e;
  }
}

/** Alterna publicidad y tips, y recorre cada lista en orden. */
function siguienteTema() {
  const props = PropertiesService.getScriptProperties();
  const n = Number(props.getProperty('CONTADOR') || 0);
  props.setProperty('CONTADOR', String(n + 1));
  const ronda = Math.floor(n / 2);
  if (n % 2 === 0) {
    return { tipo: 'publicidad', asunto: SERVICIOS[ronda % SERVICIOS.length] };
  }
  return { tipo: 'tip', asunto: TIPS[ronda % TIPS.length] };
}

function recordarTitulo(titulo) {
  const props = PropertiesService.getScriptProperties();
  const previos = JSON.parse(props.getProperty('TITULOS_PREVIOS') || '[]');
  previos.unshift(titulo);
  props.setProperty('TITULOS_PREVIOS', JSON.stringify(previos.slice(0, 12)));
}

// ── Gemini ───────────────────────────────────────────────────────────────────

function pedirTexto(clave, tema) {
  const previos = JSON.parse(PropertiesService.getScriptProperties().getProperty('TITULOS_PREVIOS') || '[]');
  const objetivo = tema.tipo === 'publicidad'
    ? 'PUBLICIDAD del servicio: "' + tema.asunto + '". Presenta el problema que resuelve, el beneficio para el cliente y por qué contratarnos.'
    : 'DATO ÚTIL / TIP de mantenimiento sobre: "' + tema.asunto + '". Educa con 3 a 5 consejos prácticos y al final menciona de forma breve que podemos ayudar.';

  const instrucciones = [
    'Eres especialista en marketing para Instagram de una empresa de mantenimiento residencial.',
    'Empresa: ' + NEGOCIO.nombre + ', en ' + NEGOCIO.ciudad + '.',
    'Público: ' + NEGOCIO.publico + '.',
    'Diferenciadores reales: ' + NEGOCIO.diferenciadores + '.',
    'Contacto: WhatsApp ' + NEGOCIO.whatsapp + ' o mensaje directo.',
    '',
    'Escribe una publicación de Instagram. Tipo: ' + objetivo,
    '',
    'Reglas:',
    '- Español de México natural, sin faltas de ortografía, tono formal, amable y cercano.',
    '- Adapta a Cancún cuando aplique (calor, humedad, salitre, lluvias y huracanes, agua dura, rentas vacacionales).',
    '- NO inventes precios, descuentos, promociones, testimonios, certificaciones, estadísticas ni garantías.',
    '- Sin enlaces. El único contacto permitido es el WhatsApp ' + NEGOCIO.whatsapp + '.',
    '- El texto ("caption") debe tener entre 80 y 160 palabras, párrafos cortos, emojis con moderación,',
    '  y terminar con una llamada a la acción clara (WhatsApp, mensaje directo, guardar o compartir).',
    '- Entre 5 y 8 hashtags relevantes (servicio, Cancún, hogar, condominios). Ejemplos: #Cancún #Mantenimiento #LavadoDeTinacos.',
    '- prompt_imagen: descripción detallada en inglés para un generador de imágenes. Fotografía realista y profesional',
    '  relacionada directamente con el tema, en Cancún o casa tropical moderna, tonos azules y blancos con buena luz natural,',
    '  composición limpia y vertical 4:5. SIN texto, letras, logotipos ni marcas de agua en la imagen.',
    '  Si aparecen personas, técnicos con uniforme azul liso sin logotipos, trabajando de forma segura.',
    previos.length ? '- No repitas ni parafrasees estos títulos anteriores: ' + previos.join(' | ') : '',
  ].join('\n');

  const cuerpo = {
    contents: [{ role: 'user', parts: [{ text: instrucciones }] }],
    generationConfig: {
      temperature: 0.9,
      responseMimeType: 'application/json',
      responseSchema: {
        type: 'OBJECT',
        properties: {
          titulo: { type: 'STRING', description: 'Gancho corto para la primera línea' },
          caption: { type: 'STRING', description: 'Texto completo de la publicación, sin hashtags' },
          hashtags: { type: 'ARRAY', items: { type: 'STRING' } },
          texto_alternativo: { type: 'STRING', description: 'Descripción breve de la imagen para accesibilidad' },
          prompt_imagen: { type: 'STRING' },
        },
        required: ['titulo', 'caption', 'hashtags', 'prompt_imagen'],
      },
    },
  };

  const resp = llamarGemini(clave, MODELO_TEXTO, cuerpo);
  const partes = (resp.candidates && resp.candidates[0] && resp.candidates[0].content && resp.candidates[0].content.parts) || [];
  const texto = partes.map(p => p.text || '').join('');
  if (!texto) throw new Error('Gemini no devolvió texto: ' + JSON.stringify(resp).slice(0, 500));
  const post = JSON.parse(texto);
  post.hashtags = (post.hashtags || []).map(h => '#' + String(h).replace(/^#+/, '').replace(/\s+/g, ''));
  return post;
}

function pedirImagen(clave, prompt) {
  const cuerpo = {
    contents: [{ role: 'user', parts: [{ text: prompt + '\nVertical 4:5 photo for Instagram. No text, no letters, no logos, no watermarks.' }] }],
    generationConfig: {
      responseModalities: ['IMAGE'],
      imageConfig: { aspectRatio: '4:5' },
    },
  };
  const resp = llamarGemini(clave, MODELO_IMAGEN, cuerpo);
  const partes = (resp.candidates && resp.candidates[0] && resp.candidates[0].content && resp.candidates[0].content.parts) || [];
  const img = partes.find(p => p.inlineData && p.inlineData.data);
  if (!img) throw new Error('Gemini no devolvió imagen: ' + JSON.stringify(resp).slice(0, 500));
  const tipo = img.inlineData.mimeType || 'image/png';
  const ext = tipo.indexOf('jpeg') >= 0 ? 'jpg' : 'png';
  const nombre = 'instagram-fc-' + Utilities.formatDate(new Date(), 'America/Cancun', 'yyyy-MM-dd') + '.' + ext;
  return Utilities.newBlob(Utilities.base64Decode(img.inlineData.data), tipo, nombre);
}

function llamarGemini(clave, modelo, cuerpo) {
  const url = 'https://generativelanguage.googleapis.com/v1beta/models/' + modelo + ':generateContent';
  let ultimo = '';
  for (let intento = 1; intento <= 3; intento++) {
    const r = UrlFetchApp.fetch(url, {
      method: 'post',
      contentType: 'application/json',
      headers: { 'x-goog-api-key': clave },
      payload: JSON.stringify(cuerpo),
      muteHttpExceptions: true,
    });
    const codigo = r.getResponseCode();
    if (codigo === 200) return JSON.parse(r.getContentText());
    ultimo = 'Gemini (' + modelo + ') respondió ' + codigo + ': ' + r.getContentText().slice(0, 500);
    if (codigo !== 429 && codigo < 500) break; // errores de clave o de petición: no reintentar
    Utilities.sleep(20000 * intento);
  }
  throw new Error(ultimo);
}

// ── Correo ───────────────────────────────────────────────────────────────────

function enviarCorreo(destino, fecha, tema, post, imagen, errorImagen) {
  const textoCompleto = post.caption.trim() + '\n\n' + post.hashtags.join(' ');
  const etiqueta = tema.tipo === 'publicidad' ? 'Publicidad' : 'Tip útil';
  const asunto = '📸 Instagram del viernes ' + fecha + ' — ' + post.titulo;

  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  let html = '<div style="font-family:Arial,sans-serif;max-width:560px;color:#1f2937">' +
    '<h2 style="color:#0b4f9c;margin-bottom:4px">Publicación de Instagram lista</h2>' +
    '<p style="margin-top:0;color:#6b7280">' + etiqueta + ' · ' + esc(tema.asunto) + '</p>';

  if (imagen) {
    html += '<img src="cid:foto" style="width:100%;border-radius:8px" alt="' + esc(post.texto_alternativo || '') + '">' +
      '<p style="font-size:13px;color:#6b7280">La imagen también va adjunta: descárgala desde el celular.</p>';
  } else {
    html += '<div style="background:#fef3c7;padding:12px;border-radius:8px">' +
      '<b>Esta vez Gemini no generó la imagen.</b><br>Copia este prompt en la app de Gemini para crearla:<br><br>' +
      '<i>' + esc(post.prompt_imagen) + '</i><br><br><span style="font-size:12px">Detalle: ' + esc(errorImagen) + '</span></div>';
  }

  html += '<h3 style="color:#0b4f9c">Texto para copiar</h3>' +
    '<div style="background:#f3f4f6;padding:14px;border-radius:8px;white-space:pre-wrap">' + esc(textoCompleto) + '</div>' +
    (post.texto_alternativo ? '<p style="font-size:13px"><b>Texto alternativo</b> (Configuración avanzada → Accesibilidad): ' + esc(post.texto_alternativo) + '</p>' : '') +
    '<h3 style="color:#0b4f9c">Para publicar</h3>' +
    '<ol><li>Guarda la imagen en tu celular.</li><li>En Instagram: <b>+ → Publicación</b> y elige la imagen.</li>' +
    '<li>Pega el texto. Revisa que todo sea correcto antes de compartir.</li></ol></div>';

  const opciones = { htmlBody: html, name: 'Instagram FC (automático)' };
  if (imagen) {
    opciones.attachments = [imagen];
    opciones.inlineImages = { foto: imagen };
  }
  MailApp.sendEmail(destino, asunto, textoCompleto, opciones);
}
