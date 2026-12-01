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

**Lokales SEO** (bei Dienstleistern mit Einzugsgebiet) – Ort im Title und in H1 oder Unterzeile, NAP (Name, Adresse, Telefon) einheitlich auf Seite, Impressum und Google-Unternehmensprofil, Seiten pro Leistung und ggf. pro Ort mit echtem Inhalt (keine Städte-Spam-Kopien). Zeigt die SERP ein Local Pack, ist das **Google-Unternehmensprofil** meist der größte Hebel – im Bericht ausdrücklich nennen.
**CMS-Artefakte** – bei WordPress mit Rank Math/Yoast typisch: Startseite als `Article` mit „Verfasst von“/„Lesedauer“ in den Twitter-Tags, Autorenarchiv `/author/<loginname>/` verrät den Login-Namen, Menülinks auf `?page_id=…` statt auf die schöne URL, `SearchAction` ohne echte Suche.

## 3. Daten beschaffen
Direkter Abruf (curl, WebFetch) kann in Sandbox-Umgebungen blockiert sein, und Markdown-Konverter entfernen `<head>`, JSON-LD und Skripte. Mit DataForSEO-Tools (MCP) dann:
- `on_page_instant_pages` mit `enable_javascript: true` liefert Title, Description, Überschriften, Canonical, OG-Tags, Wortzahl, Checks.
- **Rohdaten per `custom_js`** im selben Aufruf, z. B.:
  `meta={}; meta.lang=document.documentElement.lang; meta.ld=[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>s.textContent).join(' ||| ').slice(0,4000); meta;`
  Ergebnis steht in `custom_js_response`. So lassen sich JSON-LD, `lang`, hreflang usw. prüfen.
- `on_page_lighthouse` – **misst nur Desktop**. Mobile Werte separat (PageSpeed Insights/CrUX) prüfen oder als offen markieren.
- `serp_organic_live_advanced` mit `location_name` des Ziellands für die SERP zum Fokus-Keyword (Local Pack, AI Overview, Verzeichnisse?).
- `on_page_content_parsing` scheitert gelegentlich; dann instant_pages + custom_js nutzen.
- `robots.txt` und Sitemaps lassen sich per WebFetch lesen (reiner Text/XML).
Keine Ranking- oder Suchvolumen-Zahlen erfinden. Fehlende Daten als offen kennzeichnen.

## 4. Bericht
Tabelle mit Spalten: Priorität (Hoch/Mittel/Niedrig), Seite/Fundstelle, Problem, Fix. Hoch = verhindert Indexierung, trifft die Suchintention nicht oder zielt auf ein Keyword ohne Suchvolumen. Auch Gutes kurz nennen (z. B. sehr gute Ladezeit), damit niemand funktionierende Dinge umbaut. Danach maximal 3 Sätze Gesamteinschätzung. Wenn der Nutzer zustimmt, Fixes direkt im Code umsetzen.
