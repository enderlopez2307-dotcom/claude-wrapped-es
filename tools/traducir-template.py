"""One time: turns the English template from claude-wrapped (commit 83ac1a5) into Spanish. Kept for the record.
Every replacement must match exactly once (or the count given), so a changed upstream file fails loudly."""
import pathlib, sys
p = pathlib.Path(__file__).resolve().parents[1] / 'assets' / 'template.html'
s = p.read_text()
R = [
 ('<html lang="en">', '<html lang="es">'),
 ('<link rel="icon" href="__AIS_LOGO_DARK__">\n', ''),
 # helpers
 ("const fmt = n => Math.round(n || 0).toLocaleString('en-US');", "const fmt = n => Math.round(n || 0).toLocaleString('de-DE');"),
 ("""const short = n => { n = n || 0; const a = Math.abs(n);
  if (a >= 1e12) return (n/1e12).toFixed(1).replace(/\\.0$/,'')+'T';
  if (a >= 1e9) return (n/1e9).toFixed(1).replace(/\\.0$/,'')+'B';
  if (a >= 1e6) return (n/1e6).toFixed(1).replace(/\\.0$/,'')+'M';
  if (a >= 1e4) return (n/1e3).toFixed(0)+'K';
  return fmt(n); };""",
  """const dec = x => x.toFixed(1).replace(/\\.0$/,'').replace('.', ',');
const short = n => { n = n || 0; const a = Math.abs(n);
  if (a >= 1e12) return dec(n/1e12)+' bill.';
  if (a >= 1e9) return dec(n/1e9)+' mil M';
  if (a >= 1e6) return dec(n/1e6)+' M';
  if (a >= 1e4) return (n/1e3).toFixed(0)+' mil';
  return fmt(n); };
const shortLong = n => { n = n || 0; const a = Math.abs(n);
  if (a >= 1e12) return dec(n/1e12)+' billones de';
  if (a >= 1e9) return dec(n/1e9)+' mil millones de';
  if (a >= 1e6) return dec(n/1e6)+' millones de';
  return fmt(n); };"""),
 ("const MONTHS = ['January','February','March','April','May','June','July','August','September','October','November','December'];",
  "const MONTHS = ['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];"),
 ("const DAYS = ['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];",
  "const DAYS = ['domingo','lunes','martes','miércoles','jueves','viernes','sábado'];\nconst cap1 = s => s.charAt(0).toUpperCase() + s.slice(1);"),
 ("const dateLong = k => { const d = dt(k); return `${MONTHS[d.getMonth()]} ${d.getDate()}`; };",
  "const dateLong = k => { const d = dt(k); return `${d.getDate()} de ${MONTHS[d.getMonth()]}`; };"),
 ("const pct = x => { const p = x*100; return p >= 10 ? Math.round(p)+'%' : p >= 1 ? p.toFixed(1).replace(/\\.0$/,'')+'%' : '<1%'; };",
  "const pct = x => { const p = x*100; return p >= 10 ? Math.round(p)+'%' : p >= 1 ? dec(p)+'%' : '<1%'; };"),
 ("const LOGO_DARK = \"__AIS_LOGO_DARK__\", LOGO_LIGHT = \"__AIS_LOGO_LIGHT__\";\n", ""),
 ("timeU = useMin ? 'minutes' : 'hours';", "timeU = useMin ? 'minutos' : 'horas';"),
 # cover
 ("claude wrapped ${YEAR} &#183; your year with claude &#183; claude wrapped ${YEAR} &#183; your year &#183;",
  "claude wrapped ${YEAR} &#183; tu año con claude &#183; claude wrapped ${YEAR} &#183; tu año &#183;"),
 ("${firstName ? esc(firstName) + ', this is' : 'This is'}", "${firstName ? esc(firstName) + ', este es' : 'Este es'}"),
 ('Your ${YEAR}<br>Claude<br>Wrapped', 'Tu ${YEAR}<br>Claude<br>Wrapped'),
 ('Every session, every prompt, and every late night with Claude, wrapped into one story.',
  'Cada sesión, cada prompt y cada noche larga con Claude, en una sola historia.'),
 ("Let's go</button>", 'Empezar</button>'),
 ('Sound on for the full experience. Made from your Claude history on this computer. Nothing leaves it.',
  'Sube el volumen. Hecho con tu historial de Claude en esta computadora. Nada sale de ella.'),
 # intro
 ('${YEAR} was a big year for you and Claude.', '${YEAR} fue un gran año para ti y Claude.'),
 ("You asked. Claude built.<br>Let's look back at all of it.", 'Tú pediste. Claude construyó.<br>Vamos a verlo todo.'),
 # first prompt
 ('Where it started', 'Donde empezó'),
 ("${dateLong(fp.date)}. Your first prompt of ${YEAR}${D.coverage && D.coverage.partial ? ' (as far back as your history goes)' : ''}:",
  "${cap1(dateLong(fp.date))}. Tu primer prompt de ${YEAR}${D.coverage && D.coverage.partial ? ' (hasta donde llega tu historial)' : ''}:"),
 ("${fp.project ? 'In <b>' + esc(fp.project) + '</b>. ' : ''}Everything after this started with that one line.",
  "${fp.project ? 'En <b>' + esc(fp.project) + '</b>. ' : ''}Todo lo que vino después empezó con esa línea."),
 # days
 ('Showing up', 'Constancia'),
 ('You opened Claude on <span style="color:#6C4BFF">${fmt(T.activeDays)}</span> days this year.',
  'Abriste Claude <span style="color:#6C4BFF">${fmt(T.activeDays)}</span> días este año.'),
 ("Your longest streak: ${plural(T.longestStreak, 'day')} in a row${T.streakEnd ? ', ending ' + dateLong(T.streakEnd) : ''}.",
  "Tu racha más larga: ${plural(T.longestStreak, 'día')} seguidos${T.streakEnd ? ', hasta el ' + dateLong(T.streakEnd) : ''}."),
 # quiz
 ('Quick game', 'Juego rápido'),
 ("How many ${useHours ? 'hours do you think you spent with Claude' : 'prompts do you think you sent'} this year?",
  "¿Cuántas ${useHours ? 'horas crees que pasaste con Claude' : 'prompts crees que enviaste'} este año?"),
 ("'Nailed it. You know yourself.' : 'Not quite. Here is the real number.'", "'¡Acertaste! Te conoces bien.' : 'Casi. Este es el número real.'"),
 # hours
 ('Time well spent', 'Tiempo bien usado'),
 ('<div class="h2 a" style="--d:.2s">You spent</div>', '<div class="h2 a" style="--d:.2s">Pasaste</div>'),
 ('${timeU} with Claude.</div>', '${timeU} con Claude.</div>'),
 ("That's ${hours >= 48 ? fmt(Math.round(hours / 24)) + ' full days' : hours >= 8 ? Math.round(hours / 8) + ' full workdays' : 'a solid start'}.",
  "Son ${hours >= 48 ? fmt(Math.round(hours / 24)) + ' días enteros' : hours >= 8 ? Math.round(hours / 8) + ' jornadas de trabajo' : 'un buen comienzo'}."),
 ('And because you ran sessions side by side, Claude itself logged <b>${fmt(T.claudeHours)} hours</b> of work for you.',
  'Y como abrías sesiones en paralelo, Claude registró <b>${fmt(T.claudeHours)} horas</b> de trabajo para ti.'),
 # words
 ('The conversation', 'La conversación'),
 ('You sent <span data-count="${T.prompts}">0</span> prompts.', 'Enviaste <span data-count="${T.prompts}">0</span> prompts.'),
 ('Claude wrote back ${short(T.claudeWords)} words.', 'Claude te respondió ${shortLong(T.claudeWords)} palabras.'),
 ("`That's about ${fmt(Math.round(novels))} novel${Math.round(novels) === 1 ? '' : 's'} worth of words.` : `That's ${fmt(T.claudeWords)} words, written just for you.`",
  "`Son unas ${fmt(Math.round(novels))} novela${Math.round(novels) === 1 ? '' : 's'} de palabras.` : `Son ${fmt(T.claudeWords)} palabras, escritas solo para ti.`"),
 # model
 ('Out of every model you used this year,', 'De todos los modelos que usaste este año,'),
 ('one was your favorite.', 'uno fue tu favorito.'),
 ('Your top model', 'Tu modelo favorito'),
 ('${pct(topModel.share)} of everything Claude did for you ran on ${esc(topModel.name)}.',
  'El ${pct(topModel.share)} de todo lo que Claude hizo por ti fue con ${esc(topModel.name)}.'),
 ('The rest of your lineup', 'El resto de tu equipo'),
 # projects
 ('Your top projects', 'Tus proyectos principales'),
 ('The places you kept coming back to.', 'Los sitios a los que siempre volvías.'),
 ("${fmt(p1.hours)} hours &#183; ${plural(p1.sessions, 'session')}", "${fmt(p1.hours)} horas &#183; ${plural(p1.sessions, 'sesión', 'sesiones')}"),
 ("${fmt(p.hours)} hours &#183; ${plural(p.prompts, 'prompt')}", "${fmt(p.hours)} horas &#183; ${plural(p.prompts, 'prompt')}"),
 # chat app
 ('In the Claude app', 'En la app de Claude'),
 ('<div class="h2 a mt1" style="--d:.2s">You started</div>', '<div class="h2 a mt1" style="--d:.2s">Empezaste</div>'),
 ('chats with Claude.</div>', 'chats con Claude.</div>'),
 ('messages back and forth', 'mensajes de ida y vuelta'),
 ('artifacts Claude made for you', 'artefactos que Claude hizo para ti'),
 ("${CH.projects === 1 ? 'project' : 'projects'} you set up", "${CH.projects === 1 ? 'proyecto' : 'proyectos'} que creaste"),
 ('files you shared', 'archivos que compartiste'),
 ('Your longest chat, "${esc(CH.longest.name)}", went ${fmt(CH.longest.messages)} messages deep.',
  'Tu chat más largo, "${esc(CH.longest.name)}", llegó a ${fmt(CH.longest.messages)} mensajes.'),
 # skills
 ('On repeat', 'En bucle'),
 ("Your most-played ${(D.skills || []).length ? 'skills' : 'commands'}.", "Tus ${(D.skills || []).length ? 'skills' : 'comandos'} más usados."),
 ("played ${plural(s.count, 'time')}", "usado ${plural(s.count, 'vez', 'veces')}"),
 ('/${esc(list[0].name)} was your song of the year.', '/${esc(list[0].name)} fue tu canción del año.'),
 # tools
 ("const label = n => n === 'MCP' ? 'Connectors (MCP)' : n === 'Task' || n === 'Agent' ? 'Subagents' : n;",
  "const label = n => n === 'MCP' ? 'Conectores (MCP)' : n === 'Task' || n === 'Agent' ? 'Subagentes' : n;"),
 ("Claude's toolbox", 'La caja de herramientas'),
 ('Your most-used tool was <span style="color:#C8F43A">', 'Tu herramienta más usada fue <span style="color:#C8F43A">'),
 ('times Claude reached for it', 'veces que Claude la usó'),
 # genres
 ('Your genres', 'Tus géneros'),
 ("You used Claude for ${plural(D.useCases.length, 'kind')} of work. Your top genre was ${esc(top1.name)}.",
  "Usaste Claude para ${plural(D.useCases.length, 'tipo')} de trabajo. Tu género principal: ${esc(top1.name)}."),
 # languages
 ('<div class="kicker a" style="--d:.1s">Languages</div>', '<div class="kicker a" style="--d:.1s">Lenguajes</div>'),
 ('Your top language was ${esc(L[0].name)}.', 'Tu lenguaje principal fue ${esc(L[0].name)}.'),
 # clock
 ('Your Claude clock', 'Tu reloj de Claude'),
 ("You're ${/^[aeiou]/i.test(D.clock?.label || 'Builder') ? 'an' : 'a'} <span style=\"color:#FF7AB8\">${esc(D.clock?.label || 'Builder')}</span>.",
  "Eres <span style=\"color:#FF7AB8\">${esc(D.clock?.label || 'Constructor')}</span>."),
 ('>PEAK HOUR</text>', '>HORA PICO</text>'),
 ("[['12a',50,1.5],['6a',99,51],['12p',50,100],['6p',1,51]]", "[['0 h',50,1.5],['6 h',99,51],['12 h',50,100],['18 h',1,51]]"),
 ('Your busiest day of the week: ${topDay}.', 'Tu día más activo de la semana: el ${topDay}.'),
 # biggest day
 ("? `${Math.floor(ls.minutes/60)} hours ${ls.minutes % 60} minutes` : `${ls.minutes} minutes`)",
  "? `${Math.floor(ls.minutes/60)} horas y ${ls.minutes % 60} minutos` : `${ls.minutes} minutos`)"),
 ('Your biggest day', 'Tu día más fuerte'),
 ('${dateLong(b.date)} was a big one.', 'El ${dateLong(b.date)} fue enorme.'),
 ('<span>prompts</span></div>', '<span>prompts</span></div>'),
 ("hours of Claude work${b.hours && b.claudeHours > b.hours * 1.2 ? ' in ' + b.hours + ' real hours' : ''}",
  "horas de trabajo de Claude${b.hours && b.claudeHours > b.hours * 1.2 ? ' en ' + String(b.hours).replace('.', ',') + ' horas reales' : ''}"),
 ('<b>${DAYS[dt(b.date).getDay()].slice(0,3)}</b><span>${DAYS[dt(b.date).getDay()]}, ${dateLong(b.date)}</span>',
  '<b>${cap1(DAYS[dt(b.date).getDay()].slice(0,3))}</b><span>${cap1(DAYS[dt(b.date).getDay()])}, ${dateLong(b.date)}</span>'),
 ("Your longest session ran ${lsTxt}${ls.project ? ' in ' + esc(ls.project) : ''}.",
  "Tu sesión más larga duró ${lsTxt}${ls.project ? ' en ' + esc(ls.project) : ''}."),
 # receipts
 ("""l: 'times Claude said "You\\'re absolutely right"', q: r.absolutelyRight ? (r.absolutelyRight > 50 ? 'It meant it every time.' : 'Claude has been working on it.') : 'Zero. Claude grew up this year.'""",
  """l: 'veces que Claude dijo "Tienes toda la razón"', q: r.absolutelyRight ? (r.absolutelyRight > 50 ? 'Y lo decía en serio.' : 'Claude lo está trabajando.') : 'Cero. Claude maduró este año.'"""),
 ("l: 'times you said please', q: r.please ? 'Claude noticed.' : 'Not once. Bold.'", "l: 'veces que dijiste por favor', q: r.please ? 'Claude lo notó.' : 'Ni una vez. Valiente.'"),
 ("l: 'times you hit Esc mid-answer', q: 'You know what you want.'", "l: 'veces que cortaste la respuesta con Esc', q: 'Sabes lo que quieres.'"),
 ("l: 'times you said thank you', q: 'Manners never go out of style.'", "l: 'veces que dijiste gracias', q: 'La educación nunca pasa de moda.'"),
 ("l: 'times you told Claude it was wrong', q: 'Keeping it honest.'", "l: 'veces que le dijiste que se equivocó', q: 'Así se mantiene honesto.'"),
 ("""l: 'times Claude got a "wow" or "perfect"', q: 'Those were good days.'""", """l: 'veces que Claude se ganó un "wow" o un "perfecto"', q: 'Esos fueron buenos días.'"""),
 ("l: 'times you swore at Claude', q: 'It happens to the best of us.'", "l: 'veces que le soltaste una grosería', q: 'Le pasa a cualquiera.'"),
 ("l: 'commits Claude helped you ship', q: 'Out the door.'", "l: 'commits que Claude te ayudó a guardar', q: 'Hecho y entregado.'"),
 ("l: 'subagents you put to work', q: 'Your own little team.'", "l: 'subagentes que pusiste a trabajar', q: 'Tu propio equipo.'"),
 ("l: 'lines of code and text Claude wrote', q: 'Line by line.'", "l: 'líneas de código y texto que escribió Claude', q: 'Línea a línea.'"),
 ("l: 'prompts typed in ALL CAPS', q: 'WE HEARD YOU.'", "l: 'prompts escritos EN MAYÚSCULAS', q: 'TE OÍMOS.'"),
 ('>The receipts</div>', '>Los recibos</div>'),
 ('We counted the little things too.', 'También contamos los detalles.'),
 # value
 ("The bill you didn't pay", 'La cuenta que no pagaste'),
 ('At API prices, your year with Claude was worth', 'A precio de API, tu año con Claude valía'),
 ("That's about $${fmt(D.value.perActiveDay)} for every day you showed up, across ${short(T.tokens)} tokens.",
  'Unos $${fmt(D.value.perActiveDay)} por cada día que lo usaste, en ${shortLong(T.tokens)} tokens.'),
 ("Estimate: your token counts times Anthropic's list prices per model. If you're on a subscription, this is not what you paid.",
  'Estimación: tus tokens por los precios de lista de Anthropic para cada modelo. Si tienes una suscripción, no es lo que pagaste.'),
 # top pct
 ('How you stack up', 'Tu lugar'),
 ('<div class="h2 a mt1" style="--d:.2s">You\'re in the</div>', '<div class="h2 a mt1" style="--d:.2s">Estás en el</div>'),
 ('of Claude Code users.</div>', 'de usuarios de Claude Code.</div>'),
 ("Estimated from your daily usage against Anthropic's published Claude Code benchmark (about $13 a day on average, under $30 for 90% of users). Each dot is 1 in 1,000.",
  'Estimado con tu uso diario frente a la cifra que publica Anthropic para Claude Code (unos 13 dólares al día de media, menos de 30 para el 90% de los usuarios). Cada punto es 1 de cada 1.000.'),
 # personality
 ('One more thing.', 'Una cosa más.'),
 ('We figured out your Claude personality.', 'Descubrimos tu personalidad de Claude.'),
 ('Your Claude personality', 'Tu personalidad de Claude'),
 ("${esc(p.name || 'The Builder')}", "${esc(p.name || 'El Constructor')}"),
 ('Runner-up: ${esc(p.runnerUp)}', 'En segundo lugar: ${esc(p.runnerUp)}'),
 # summary
 ('Your ${YEAR} Claude Wrapped', 'Tu Claude Wrapped ${YEAR}'),
 ('alt="Your Claude Wrapped summary card"', 'alt="Tu tarjeta de Claude Wrapped"'),
 ('<button id="saveBtn">Save image</button><button class="ghost" id="shareBtn">Share</button><button class="ghost" id="replayBtn">Replay</button>',
  '<button id="saveBtn">Guardar imagen</button><button class="ghost" id="shareBtn">Compartir</button><button class="ghost" id="replayBtn">Repetir</button>'),
 ("""Your ${CH ? 'Claude Code ' : ''}history starts ${dateLong(D.coverage.codeFirstDay || D.coverage.firstDay)}. Claude Code clears old sessions after 30 days by default. Set "cleanupPeriodDays": 400 in ~/.claude/settings.json for a full Wrapped next year.""",
  """Tu historial${CH ? ' de Claude Code' : ''} empieza el ${dateLong(D.coverage.codeFirstDay || D.coverage.firstDay)}. Claude Code borra las sesiones de más de 30 días. Pon "cleanupPeriodDays": 400 en ~/.claude/settings.json para tener el año completo la próxima vez."""),
 ('<div class="presented">Presented by <img src="${LOGO_DARK}" alt="AIS"></div>\n    <div class="unofficial">An unofficial fan project. Not affiliated with Anthropic or Spotify.</div>',
  '<div class="presented">Versión en español: enderlopez.com</div>\n    <div class="unofficial">Proyecto no oficial, basado en claude-wrapped de Nate Herk. Sin relación con Anthropic ni con Spotify.</div>'),
 # card
 ("{ name: 'orange', bg: '#E2653A', fg: '#161412', panel: '#161412', pfg: '#FFF6EA', ac: '#FFF6EA', logo: 'light' }", "{ name: 'naranja', bg: '#E2653A', fg: '#161412', panel: '#161412', pfg: '#FFF6EA', ac: '#FFF6EA' }"),
 ("{ name: 'violet', bg: '#6C4BFF', fg: '#FFF8EE', panel: '#C8F43A', pfg: '#161412', ac: '#C8F43A', logo: 'dark' }", "{ name: 'violeta', bg: '#6C4BFF', fg: '#FFF8EE', panel: '#C8F43A', pfg: '#161412', ac: '#C8F43A' }"),
 ("{ name: 'ink',    bg: '#161412', fg: '#F3EEE3', panel: '#E2653A', pfg: '#161412', ac: '#FFC53D', logo: 'dark' }", "{ name: 'negro',  bg: '#161412', fg: '#F3EEE3', panel: '#E2653A', pfg: '#161412', ac: '#FFC53D' }"),
 ("{ name: 'pink',   bg: '#FF7AB8', fg: '#161412', panel: '#161412', pfg: '#FF7AB8', ac: '#161412', logo: 'light' }", "{ name: 'rosa',   bg: '#FF7AB8', fg: '#161412', panel: '#161412', pfg: '#FF7AB8', ac: '#161412' }"),
 ("  const imgs = {}; const load = src => new Promise(r => { const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = src; });\n", ""),
 ("    imgs.dark ||= await load(LOGO_DARK); imgs.light ||= await load(LOGO_LIGHT);\n", ""),
 ("const nm = firstName ? `${firstName}'s year` : 'My year'; x.font = F(800, 96); x.fillText(ell(nm, 720), 80, 230);\n    x.font = F(800, 96); x.fillText('with Claude', 80, 322);",
  "const nm = firstName ? `El año de ${firstName}` : 'Mi año'; x.font = F(800, 96); x.fillText(ell(nm, 720), 80, 230);\n    x.font = F(800, 96); x.fillText('con Claude', 80, 322);"),
 ("x.fillText('MY CLAUDE PERSONALITY', 120, 450);", "x.fillText('MI PERSONALIDAD DE CLAUDE', 120, 450);"),
 ("const ps = fit(p.name || 'The Builder', 840, 120, 60); x.font = F(800, ps); x.fillText(p.name || 'The Builder', 120, 450 + ps + 10);",
  "const ps = fit(p.name || 'El Constructor', 840, 120, 60); x.font = F(800, ps); x.fillText(p.name || 'El Constructor', 120, 450 + ps + 10);"),
 ("col('TOP MODELS', D.models.map(m => m.name), 80); else col('TOP GENRES', genres, 80);", "col('MODELOS', D.models.map(m => m.name), 80); else col('GÉNEROS', genres, 80);"),
 ("col((D.skills || []).length || (D.slash || []).length ? 'TOP SKILLS' : 'TOP TOOLS', sk, 560);", "col((D.skills || []).length || (D.slash || []).length ? 'SKILLS' : 'HERRAMIENTAS', sk, 560);"),
 ("col('IN THE CLAUDE APP', [plural(CH.conversations, 'chat'), plural(CH.artifacts, 'artifact'), plural(CH.projects, 'project')], 560);",
  "col('EN LA APP DE CLAUDE', [plural(CH.conversations, 'chat'), plural(CH.artifacts, 'artefacto'), plural(CH.projects, 'proyecto')], 560);"),
 ("const stats = [[fmt(timeN), timeU + ' with Claude'], [fmt(T.prompts), 'prompts sent'], [fmt(T.activeDays), 'days active'],\n      D.value?.topPct != null ? [`Top ${D.value.topPct}%`, 'of Claude Code users'] : T.tokens ? [short(T.tokens), 'tokens'] : [fmt(T.chats || T.sessions), CH ? 'chats' : 'sessions']];",
  "const stats = [[fmt(timeN), timeU + ' con Claude'], [fmt(T.prompts), 'prompts enviados'], [fmt(T.activeDays), 'días activos'],\n      D.value?.topPct != null ? [`Top ${D.value.topPct}%`, 'de Claude Code'] : T.tokens ? [short(T.tokens), 'tokens'] : [fmt(T.chats || T.sessions), CH ? 'chats' : 'sesiones']];"),
 ("x.fillText('TOP GENRE', 80, 1655); x.font = F(800, 52); x.fillText(ell(g ? g.name : 'Building', 920), 80, 1718);",
  "x.fillText('GÉNERO PRINCIPAL', 80, 1655); x.font = F(800, 52); x.fillText(ell(g ? g.name : 'Crear apps y webs', 920), 80, 1718);"),
 ("    // footer: presented by AIS\n    x.globalAlpha = .25; x.fillRect(80, 1770, 920, 3); x.globalAlpha = 1;\n    x.font = M(700, 24); x.fillText('PRESENTED BY', 80, 1846);\n    const logo = th.logo === 'dark' ? imgs.dark : imgs.light; if (logo) { const h = 62, w = logo.width * h / logo.height; x.drawImage(logo, 300, 1802, w, h); }\n",
  "    // footer\n    x.globalAlpha = .25; x.fillRect(80, 1770, 920, 3); x.globalAlpha = 1;\n    x.font = M(700, 24); x.fillText('ENDERLOPEZ.COM', 80, 1846);\n"),
 ("aria-label=\"${t.name} theme\"", "aria-label=\"color ${t.name}\""),
 ("title: `My ${YEAR} Claude Wrapped`, text: `My ${YEAR} Claude Wrapped. Make yours with /claude-wrapped`", "title: `Mi Claude Wrapped ${YEAR}`, text: `Mi Claude Wrapped ${YEAR}. Haz el tuyo con /claude-wrapped`"),
 # chrome
 ('aria-label="Previous"', 'aria-label="Anterior"'), ('aria-label="Next"', 'aria-label="Siguiente"'),
 ('aria-label="Pause"', 'aria-label="Pausa"'), ('aria-label="Sound"', 'aria-label="Sonido"'),
 ('<span>PAUSED</span>', '<span>EN PAUSA</span>'),
]
bad = []
for a, b in R:
    n = s.count(a)
    if n != 1:
        bad.append(f'expected 1 match, found {n}: {a[:90]}')
        continue
    s = s.replace(a, b)
if bad:
    sys.exit('\n'.join(bad))
p.write_text(s)
print(len(R), 'replacements')
