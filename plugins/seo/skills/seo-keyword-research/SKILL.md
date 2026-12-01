---
name: seo-keyword-research
description: Keyword-Recherche und Content-Planung mit echten Daten (Suchvolumen, Keyword Difficulty, Suchintention, Wettbewerber), bevorzugt über DataForSEO-Tools. Use for Keyword-Recherche, keyword ideas, Themencluster, Content-Plan, "wofür sollen wir ranken", competitor keywords.
---

# Keyword-Recherche

Ergebnis: eine priorisierte Keyword-Liste, gruppiert in Themencluster, je Cluster eine Zielseite (bestehend oder neu). Zahlen nur aus Tools, nie geschätzt ohne Kennzeichnung.

## 1. Rahmen klären
- Angebot, Zielgruppe, Land und Sprache (Standard für DACH: `location_name` Germany/Austria/Switzerland, `language_code` de).
- Seed-Keywords (3–10) aus Angebot, bestehenden Seiten und Kundenfragen.
- Domain des Projekts und 2–5 Wettbewerber, falls bekannt.

## 2. Daten sammeln (DataForSEO-MCP, wenn vorhanden)
| Schritt | Tool |
|---|---|
| Ideen aus Seeds | `dataforseo_labs_google_keyword_ideas`, `..._keyword_suggestions`, `..._related_keywords` |
| Volumen, CPC, Trend | `dataforseo_labs_google_keyword_overview` oder `kw_data_google_ads_search_volume` |
| Schwierigkeit | `dataforseo_labs_bulk_keyword_difficulty` |
| Suchintention | `dataforseo_labs_search_intent` |
| Wofür rankt die Domain schon | `dataforseo_labs_google_ranked_keywords` |
| Lücken ggü. Wettbewerb | `dataforseo_labs_google_competitors_domain`, `..._domain_intersection` |
| SERP prüfen | `serp_organic_live_advanced` |

Sparsam abfragen: Seeds bündeln, `limit` setzen, Kosten im Blick. Ohne Tools: Liste als Hypothese liefern und sagen, dass Volumen fehlen.

**Erfahrungswerte:**
- **Lokale Anbieter:** `keyword_ideas` driftet in die Kategorie ab und liefert z. B. „webdesign münchen“ statt Orte im Einzugsgebiet. Besser eine explizite Liste *Leistung × Orte* bauen (Kreis, Städte, Nachbarorte, „in der Nähe“-Varianten) und mit `kw_data_google_ads_search_volume` abfragen. Fehlt ein Keyword in der Antwort, hat es **kein messbares Volumen** – das ist ein Ergebnis, kein Fehler.
- Regionsbegriffe („Hochtaunuskreis“) werden oft kaum gesucht; Städtenamen schon. Prüfen, bevor Title und H1 darauf ausgerichtet werden.
- **Neue Domains** (wenige Monate alt) liefern bei `ranked_keywords` und `domain_rank_overview` leere Ergebnisse. Dann SERP-Stichproben mit `serp_organic_live_advanced` machen statt „rankt nirgends“ zu folgern.
- SERP-Typ beachten: Local Pack + Verzeichnisse (Das Örtliche, 11880 …) oben → Google-Unternehmensprofil und Branchenbucheinträge zählen mehr als reine On-Page-Optimierung.

## 3. Auswerten
- Filtern: irrelevante Begriffe, falscher Intent, Marken von Wettbewerbern (außer Vergleichsseiten).
- Clustern: Keywords, die dieselbe SERP/Intention teilen, gehören auf eine Seite. Bei Zweifel SERP-Überschneidung der Top-10 prüfen.
- Priorisieren: Potenzial = Volumen × Relevanz für das Geschäft ÷ Schwierigkeit. Long-Tail mit klarer Kaufabsicht schlägt großes Volumen mit Info-Absicht, wenn es um Umsatz geht.
- Lokales: Varianten mit Ort („… München“) und DACH-Unterschiede beachten.

## 4. Ausgabe
1. Tabelle pro Cluster: Haupt-Keyword, Neben-Keywords, Volumen, KD, Intent, Zielseite (URL oder „neu“), Priorität.
2. Top 5 Maßnahmen (neue Seite, bestehende Seite erweitern, interne Verlinkung).
3. Annahmen und Datenstand (Datum, Land, Sprache).
Auf Wunsch als CSV/Tabelle exportieren.
