// Spanish text for Claude Wrapped. The scanner keeps its English keys inside; everything a person reads comes from here.

export const GENEROS = {
  'Building apps & sites': 'Crear apps y webs',
  'Fixing bugs': 'Arreglar errores',
  'Automation & agents': 'Automatizaciones y agentes',
  'Writing & content': 'Escribir y crear contenido',
  'Data & analysis': 'Datos y análisis',
  'Research & learning': 'Investigar y aprender',
  'Design & media': 'Diseño, imagen y video',
  'DevOps & setup': 'Instalar y configurar',
  'Refactoring & cleanup': 'Ordenar y limpiar código',
  'Testing & review': 'Probar y revisar',
  'Everything else': 'Todo lo demás',
};

export const PERSONALIDADES = {
  architect: { name: 'El Arquitecto', tagline: 'Viniste a construir, y construiste mucho.', desc: 'Casi todo tu tiempo con Claude fue para crear cosas: archivos nuevos, cambios grandes, sistemas enteros. Tú dibujas los planos y Claude pone los ladrillos.' },
  owl: { name: 'El Búho', tagline: 'Tus mejores ideas llegan de noche.', desc: 'Muchos de tus prompts llegaron después de las 9 de la noche. Mientras todos dormían, tú y Claude seguían sacando cosas.' },
  lark: { name: 'El Madrugador', tagline: 'Primero el café, después Claude.', desc: 'Haces tu mejor trabajo antes de que la mayoría abra la computadora. En tus mañanas pasa la magia.' },
  delegator: { name: 'El Delegador', tagline: '¿Para qué hacerlo solo si puedes tener un equipo?', desc: 'Lanzaste subagentes como un jefe con presupuesto infinito para contratar. Usas Claude como un equipo, no como un chat.' },
  shipper: { name: 'El Lanzador', tagline: 'Si no está guardado, no pasó.', desc: 'Tus sesiones terminan en commits. Tratas a Claude como un compañero que tiene que sacar las cosas a la calle.' },
  toolsmith: { name: 'El Inventor', tagline: 'Creaste las herramientas que crean las cosas.', desc: 'Skills, comandos y conectores mueven tu trabajo. Convertiste a Claude en tu propia máquina a medida.' },
  marathoner: { name: 'El Maratonista', tagline: 'No empiezas una sesión. Te mudas a ella.', desc: 'Tus sesiones son largas y profundas. Cuando agarras un problema, no lo sueltas hasta que está hecho.' },
  speedrunner: { name: 'El Velocista', tagline: 'Entras, lo haces, siguiente.', desc: 'Muchas sesiones cortas y certeras. Sabes lo que quieres, lo pides y sigues.' },
  wordsmith: { name: 'El Escritor', tagline: 'Tu teclado tiene voz.', desc: 'Guiones, posts, correos y esquemas. Claude fue más tu compañero de escritura que de código.' },
  detective: { name: 'El Detective', tagline: 'Ningún error sobrevive contigo.', desc: 'Pasaste el año buscando qué estaba roto y por qué. Los mensajes de error no te asustan: te dicen dónde mirar.' },
  explorer: { name: 'El Explorador', tagline: 'Un proyecto nuevo cada vez que parpadeas.', desc: 'Saltaste por más proyectos de los que mucha gente toca en toda su carrera. La curiosidad es tu sistema operativo.' },
  diplomat: { name: 'El Diplomático', tagline: 'Educado hasta con las máquinas.', desc: 'Dijiste por favor y gracias más que casi nadie. Cuando la IA mande, tú estás en la lista de los buenos.' },
};

// The four letter code keeps its English letters inside; these are the Spanish letters and words people see.
export const CODIGO = {
  B: ['C', 'Constructor', 'Escribes más de lo que lees.'], R: ['L', 'Lector', 'Exploras antes de tocar nada.'],
  D: ['D', 'Delegador', 'Le pasas trabajo a subagentes.'], S: ['S', 'Solo', 'Tú y Claude, uno a uno.'],
  O: ['N', 'Nocturno', 'Rindes más tarde.'], L: ['M', 'Madrugador', 'Rindes más temprano.'],
  M: ['T', 'Maratón', 'Sesiones largas y profundas.'], Q: ['R', 'Rápido', 'Sesiones cortas y certeras.'],
};

export const RASGOS = { Builder: 'Constructor', 'Night owl': 'Nocturno', Delegator: 'Delegador', Marathoner: 'Maratonista' };

export const RELOJ = {
  'Night Owl': 'Búho nocturno', 'Early Bird': 'Madrugador', 'Morning Builder': 'Constructor de mañana',
  'Afternoon Grinder': 'Currante de tarde', 'Evening Shipper': 'Lanzador de tarde noche',
};

export const hora = h => `${h % 12 || 12} ${h < 12 ? 'a. m.' : 'p. m.'}`;

// Turns the scanner's data (English keys and labels) into what the Spanish page shows. Numbers are never touched.
export function traducir(data) {
  const d = structuredClone(data);
  if (d.useCases) d.useCases = d.useCases.map(u => ({ ...u, name: GENEROS[u.name] || u.name }));
  if (d.clock) {
    if (typeof d.clock.peakHour === 'number') d.clock.peakLabel = hora(d.clock.peakHour);
    d.clock.label = RELOJ[d.clock.label] || d.clock.label;
  }
  const p = d.personality;
  if (p) {
    const es = PERSONALIDADES[p.key];
    if (es) Object.assign(p, es);
    const porNombre = Object.fromEntries(Object.entries(PERSONALIDADES).map(([k, v]) => [ENGLISH_NAMES[k], v.name]));
    if (p.runnerUp) p.runnerUp = porNombre[p.runnerUp] || p.runnerUp;
    if (p.code) {
      const letras = p.code.split('');
      p.legend = letras.map(c => ({ letter: CODIGO[c]?.[0] || c, word: CODIGO[c]?.[1] || c, line: CODIGO[c]?.[2] || '' }));
      p.code = letras.map(c => CODIGO[c]?.[0] || c).join('');
    }
    if (p.traits) p.traits = p.traits.map(t => ({ ...t, label: RASGOS[t.label] || t.label }));
  }
  return d;
}

const ENGLISH_NAMES = {
  architect: 'The Architect', owl: 'The Night Owl', lark: 'The Early Bird', delegator: 'The Delegator', shipper: 'The Shipper',
  toolsmith: 'The Toolsmith', marathoner: 'The Marathoner', speedrunner: 'The Speedrunner', wordsmith: 'The Wordsmith',
  detective: 'The Detective', explorer: 'The Explorer', diplomat: 'The Diplomat',
};
