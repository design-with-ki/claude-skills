# Pflege der Bibliothek

## Neuen Skill aufnehmen
1. Quelle bewerten (Qualität, Nutzen, Überschneidungen, Lizenz). Ergebnis in `docs/` festhalten.
2. Nur Lizenzen übernehmen, die Kopieren und Ändern erlauben (MIT, Apache-2.0, BSD …). Ohne Lizenz: nicht kopieren, Idee neu schreiben.
3. Ordner nach `plugins/<plugin>/skills/<skill>/` kopieren, Lizenztext nach `LICENSES/`, Zeile in `SOURCES.md` mit Commit-Hash.
4. Prüfen, dass die `description` nicht mit bestehenden Skills kollidiert (zu breite Auslöser eingrenzen).
5. Version in `plugins/<plugin>/.claude-plugin/plugin.json` erhöhen, Eintrag in `CHANGELOG.md`.

## Eigene Anpassungen
- Kleine Ergänzungen lieber in eine eigene Datei im Skill-Ordner (z. B. `dach.md`) und in der `SKILL.md` nur verlinken. So bleiben Updates von der Quelle einfach.
- Jede Änderung in `SOURCES.md` (Status „angepasst“ + Notiz) und `CHANGELOG.md` vermerken.
- Versionen: Patch für Textkorrekturen, Minor für neue Skills/Abschnitte, Major für Umbauten.

## Updates von der Quelle übernehmen
1. Quell-Repo klonen und den Diff seit dem Commit in `SOURCES.md` ansehen: `git diff <commit>..HEAD -- skills/<skill>`.
2. Bei „original“: Ordner ersetzen. Bei „angepasst“: Änderungen einzeln übernehmen, eigene Anpassungen erhalten.
3. Commit-Hash in `SOURCES.md` aktualisieren, Version erhöhen, CHANGELOG.

## Skill verbessern, wenn er im Alltag schwächelt
Notieren, was schiefging (löst nicht aus, löst falsch aus, falsches Ergebnis), dann gezielt Description oder Anweisungen schärfen. Bei Bedarf mit dem `skill-creator` testen.
