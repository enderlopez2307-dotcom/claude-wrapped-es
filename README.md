# Claude Wrapped en español

Tu año con Claude, contado como el Wrapped de Spotify. Escribes `/claude-wrapped` en Claude Code y el historial que ya está en tu computadora se convierte en una historia de pantallas con música: tus horas, tu modelo favorito, tus skills más usados, tu día más fuerte, lo que valdría tu año a precio de API y tu personalidad de Claude. Al final hay una tarjeta para compartir.

Versión en español de [enderlopez.com](https://enderlopez.com), basada en [claude-wrapped de Nate Herk](https://github.com/nateherkai/claude-wrapped) (licencia MIT). Proyecto no oficial, sin relación con Anthropic ni con Spotify.

## Qué cambia en esta versión

- Todas las pantallas, la tarjeta y los mensajes están en español, con números en formato 4.657 y 7 p. m.
- Las 12 personalidades tienen nombre en español: El Lanzador, El Arquitecto, El Búho, El Inventor y más.
- Los recibos también cuentan lo que escribes en español: "por favor", "gracias", "perdón", y cuando Claude te dice "tienes toda la razón".
- Sin logos de terceros en la tarjeta.

## Instalar

Necesitas [Claude Code](https://claude.com/claude-code) (o la pestaña Code de la aplicación de Claude) y Node 18 o más nuevo.

Abre Claude Code y pega esto:

```
Instala el skill de https://github.com/enderlopez2307-dotcom/claude-wrapped-es en mi carpeta ~/.claude/skills/claude-wrapped. Antes de instalarlo, lee su código y dime en dos líneas si solo lee mi historial de Claude en esta computadora y si envía algo a internet.
```

Después abre un chat nuevo y escribe `/claude-wrapped`.

## Privacidad

- Lee `~/.claude/projects/**.jsonl`, `~/.claude/history.jsonl` y `~/.claude/stats-cache.json` en tu computadora. No sube nada.
- La página se guarda en `~/claude-wrapped/`. Lo único que pide a internet son las letras de la página (Google Fonts).
- La tarjeta final no enseña tus prompts ni los nombres de tus proyectos, así que puedes compartirla. Las otras pantallas sí los enseñan: míralas antes de grabarlas.

## Para que el año que viene salga completo

Claude Code borra las conversaciones de más de 30 días si no le dices lo contrario. Añade `"cleanupPeriodDays": 400` a `~/.claude/settings.json` y el Wrapped del año que viene empezará en enero.

## Licencia

MIT. Copyright (c) 2026 Nate Herk. La traducción y los cambios de esta versión también se publican con licencia MIT.
