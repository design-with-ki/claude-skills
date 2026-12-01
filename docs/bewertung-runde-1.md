# Bewertung Skill-Quellen, Runde 1 (01.12.2026)

Alle 7 Repos stehen unter **MIT-Lizenz**. Übernehmen und Anpassen ist erlaubt, solange Copyright- und Lizenzhinweis mitkommen. Alle Repos sind aktiv gepflegt (letzter Commit Oktober bis Dezember 2026). Kein Repo enthält Hooks, die automatisch Befehle ausführen würden.

**Wichtigster Befund:** Alle 7 Quellen drehen sich um Design, UI und Animation. Für **SEO** liefert nur `landing-page-design` (elayadesign) einen kurzen Abschnitt. SEO-Skills müssen wir aus anderen Quellen holen oder selbst schreiben.

| Repo | Umfang | Qualität | Nutzen für Webseiten | Empfehlung |
|---|---|---|---|---|
| jakubkrehel/skills | 16 Skills, ohne Skripte | ★★★★★ präzise, klar voneinander abgegrenzt, WCAG 2.2 mit Kriterien-Nummern | sehr hoch | **Kern übernehmen:** better-accessibility, -typography, -layout, -colors, -writing, -ui, better-interface, interface-review. Optional: break, variant, state-machine. **Weglassen:** afk, upskill |
| emilkowalski/skills | 20 Skills, ohne Skripte | ★★★★★ sehr hohes Niveau, Fokus auf Animation | hoch (Feinschliff) | **Übernehmen:** emil-design-eng, review-animations, animation-performance, mobile-native, break-ui. **Weglassen:** write-swift, animate-expo, ask-sonner. Ein Teil überschneidet sich mit better-motion von jakub, also nur ein Animations-Set wählen |
| elayadesign/ai-design-skills | 2 Skills | ★★★★ umfassend, Conversion-Texte plus SEO/AEO | sehr hoch für Landingpages | **landing-page-design übernehmen** und auf Deutsch/DACH anpassen. figma-designer nur, wenn du mit Figma arbeitest |
| codeswithroh/tastemaker | 2 Skills und 17 Python-Skripte | ★★★★ durchdacht, gegen generisches „KI-Design“ | hoch | **Später prüfen.** Schreibt Profile nach `~/.tastemaker`, lädt Icons und Fotos aus dem Netz und hat viele Skripte. Vor dem Einsatz sehe ich mir den Code genau an |
| ConardLi/garden-skills | 6 Skills, viele Skripte | ★★★★ | mittel | **web-design-engineer** ist gut, überschneidet sich aber mit den anderen. Der Rest ist überwiegend auf Chinesisch (Video, Bildgenerierung, Wissensdatenbank). **Meist weglassen** |
| MengTo/Skills | 239 Skills (102 Web-Design, 35 3D, 35 Games …) | ★★★ gemischt: 16 bis 340 Zeilen, oft einzelne Effekt-Rezepte oder auf den Autor zugeschnitten | punktuell | **Nicht als Ganzes übernehmen.** Bei Bedarf einzeln holen, z. B. landing-page, pricing-page, no-ai-design-slop, gsap-scrolltrigger-storytelling |
| Owl-Listener/designer-skills | 111 Skills in 9 Plugins | ★★ breit, aber kurz (22 bis 70 Zeilen), meist Lehrbuchwissen, das Claude ohnehin kennt | gering | **Weglassen.** Höchstens 1 oder 2 aus ux-strategy, falls du UX-Beratung machst |

## Überschneidungen, die wir auflösen müssen
- **Barrierefreiheit:** jakub better-accessibility ist deutlich besser als Owl accessibility-audit
- **Animation:** emil (tiefer) oder jakub better-motion (passt zum restlichen jakub-Set). Nur eins von beiden
- **„Kein generisches KI-Design“:** tastemaker, MengTo no-ai-design-slop, garden web-design-engineer, elaya landing-page-design. Höchstens zwei davon behalten, sonst lösen mehrere Skills gleichzeitig aus

## Vorschlag Startpaket (ca. 15 Skills) als Plugins
- `web-quality`: 8 jakub-Skills (Barrierefreiheit, Typografie, Layout, Farben, Texte, UI, Review)
- `web-motion`: 5 emil-Skills
- `landing-pages`: elaya landing-page-design (DE-Anpassung)
- `seo`: neu schreiben bzw. aus SEO-Quellen ergänzen (On-Page-Audit, Keyword-Recherche mit DataForSEO, Schema.org, technisches SEO/Core Web Vitals)
