# Skills-Bibliothek

Private Sammlung von Claude-Skills für Webseiten, UI und SEO. Das Repo ist ein **Claude-Code-Plugin-Marketplace**: Skills sind nach Thema in Plugins gruppiert, und jedes Projekt installiert nur die Plugins, die es braucht.

| Plugin | Inhalt | Quelle |
|---|---|---|
| `web-quality` | better-accessibility, better-typography, better-layout, better-colors, better-writing, better-ui, better-motion, better-interface, interface-review | jakubkrehel/skills (MIT) |
| `web-motion` | emil-design-eng, review-animations, animation-performance, choreograph, mobile-native, break-ui | emilkowalski/skills (MIT) |
| `landing-pages` | landing-page-design (+ DACH-Ergänzungen) | elayadesign/ai-design-skills (MIT), angepasst |
| `seo` | seo-onpage-audit, seo-keyword-research, seo-schema-markup, seo-technical, seo-blog-writer | eigene Skills |

Herkunft, Version und Änderungen jedes Skills stehen in [SOURCES.md](SOURCES.md).

## Nutzung in einem Projekt

### Variante A: einmalig in Claude Code (pro Rechner)
```
/plugin marketplace add design-with-ki/claude-skills
/plugin install seo@skills-bibliothek
/plugin install landing-pages@skills-bibliothek
```
Da das Repo privat ist, muss Git auf dem Rechner bei GitHub angemeldet sein (z. B. `gh auth login`).

### Variante B: pro Projekt festlegen (empfohlen)
In `.claude/settings.json` des Projekts:
```json
{
  "extraKnownMarketplaces": {
    "skills-bibliothek": {
      "source": { "source": "github", "repo": "design-with-ki/claude-skills" }
    }
  },
  "enabledPlugins": {
    "seo@skills-bibliothek": true,
    "landing-pages@skills-bibliothek": true
  }
}
```
Wer das Projekt öffnet, bekommt genau diese Plugins angeboten. Andere Projekte aktivieren andere Kombinationen.

### Variante C: einzelne Skills kopieren
Einen Skill-Ordner nach `.claude/skills/<name>/` im Projekt kopieren. Gut für Einzelfälle; Updates aus der Bibliothek kommen dann aber nicht automatisch.

### Aktualisieren
`/plugin marketplace update skills-bibliothek` holt den neuesten Stand.

## Pflege
Siehe [docs/pflege.md](docs/pflege.md): neue Skills aufnehmen, eigene Anpassungen, Updates von den Quellen übernehmen.

## Lizenzen
Übernommene Skills behalten ihre Lizenz (alle MIT), die Texte liegen in [LICENSES/](LICENSES/). Eigene Skills: MIT.
