---
name: seo-onpage-audit
description: Prüft eine Seite oder ein Projekt auf On-Page-SEO (Title, Meta-Description, Überschriften, Inhalte, interne Links, Bilder, strukturierte Daten) und liefert einen priorisierten Maßnahmenbericht. Use for an SEO audit, on-page check, "warum rankt die Seite nicht", Meta-Tags prüfen, or before launching a page.
---

# On-Page-SEO-Audit

Ziel: ein kurzer, priorisierter Bericht mit konkreten Fixes, nicht eine Checkliste mit 80 Häkchen. Jeder Befund nennt Fundstelle, Problem, Auswirkung und die fertige Korrektur (z. B. den neuen Title-Text).

## 1. Eingabe klären
- Quelle: Code im Repo (Templates, Komponenten, CMS-Felder), eine live URL oder beides. Bei Code die gerenderte Ausgabe bedenken (SSR vs. nur Client-Rendering).
- Fokus-Keyword und Suchintention pro Seite. Fehlen sie, aus Inhalt ableiten und als Annahme kennzeichnen, oder `seo-keyword-research` nutzen.
- Zielmarkt und Sprache (bei DACH: `lang`, `hreflang`, lokale Begriffe).

## 2. Prüfpunkte

**Title** – eindeutig pro Seite, Keyword vorne, ca. 50–60 Zeichen (≈ 580 px), Marke hinten. Keine Duplikate.
**Meta-Description** – 120–155 Zeichen, Nutzen + Handlungsaufforderung, Keyword einmal natürlich. Kein Rankingfaktor, aber Klickrate.
**Überschriften** – genau eine `<h1>` mit Thema der Seite; `h2`/`h3` gliedern logisch und decken Unterfragen der Suchintention ab. Keine Überschriften nur für Optik.
**Inhalt** – beantwortet die Suchintention besser als die Top-10? Erste 100 Wörter nennen das Thema. Dünne Seiten (< ~300 Wörter ohne Grund), Duplicate Content, Keyword-Stuffing markieren. E-E-A-T: Autor, Datum, Quellen, Kontakt.
**URL** – kurz, sprechend, Kleinbuchstaben, Bindestriche, Umlaute als ae/oe/ue oder konsequent UTF-8.
**Interne Links** – jede wichtige Seite ≤ 3 Klicks von der Startseite, beschreibende Ankertexte statt „hier“, keine verwaisten Seiten.
**Bilder** – sinnvolle `alt`-Texte (Barrierefreiheit zuerst), sprechende Dateinamen, moderne Formate (AVIF/WebP), `width`/`height` gesetzt, Lazy Loading außer above the fold.
**Snippets & Social** – `og:title`, `og:description`, `og:image` (1200×630), `twitter:card`.
**Indexierung** – `canonical` korrekt, kein versehentliches `noindex`, Seite in der Sitemap. Details: `seo-technical`.
**Strukturierte Daten** – passender Typ vorhanden und valide? Details: `seo-schema-markup`.

## 3. Daten nutzen, wenn verfügbar
Gibt es DataForSEO-Tools (MCP), dann:
- `on_page_instant_pages` oder `on_page_content_parsing` für die live Seite,
- `on_page_lighthouse` für Performance/Best Practices,
- `serp_organic_live_advanced` für die aktuelle SERP zum Fokus-Keyword (Wettbewerber, SERP-Features).
Ohne Tools: Code bzw. HTML direkt lesen und das sagen. Keine Ranking- oder Suchvolumen-Zahlen erfinden.

## 4. Bericht
Tabelle mit Spalten: Priorität (Hoch/Mittel/Niedrig), Seite/Fundstelle, Problem, Fix. Hoch = verhindert Indexierung oder trifft die Suchintention nicht. Danach maximal 3 Sätze Gesamteinschätzung. Wenn der Nutzer zustimmt, Fixes direkt im Code umsetzen.
