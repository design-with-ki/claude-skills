---
name: seo-technical
description: Prüft und behebt technisches SEO einer Website: Indexierung, robots.txt, XML-Sitemap, Canonicals, Weiterleitungen, hreflang, Rendering (SSR/SSG), Core Web Vitals und Mobile. Use for technical SEO, Indexierungsprobleme, Seite nicht bei Google, Sitemap, robots.txt, Core Web Vitals, Ladezeit, relaunch/migration.
---

# Technisches SEO

Zuerst klären: Framework/CMS (Next.js, Astro, WordPress, statisch …), Hosting, ob es um einen Relaunch geht. Danach in dieser Reihenfolge prüfen, weil spätere Punkte nichts bringen, wenn frühere scheitern.

## 1. Crawlbar und indexierbar
- `robots.txt`: blockiert nichts Wichtiges (auch nicht CSS/JS), verweist auf die Sitemap. Staging-Umgebungen per Auth oder `noindex` schützen, nicht nur per robots.txt.
- Meta-Robots / `X-Robots-Tag`: kein vergessenes `noindex` in Produktion.
- Statuscodes: wichtige Seiten 200, entfernte 301 auf die passendste neue Seite (nicht pauschal auf die Startseite) oder 410. Keine Weiterleitungsketten.
- Rendering: wichtiger Inhalt und Links im initialen HTML (SSR/SSG). Reines Client-Rendering als Risiko melden.
- Eine Version der Domain: https, mit oder ohne www, Trailing-Slash einheitlich, alles andere per 301.

## 2. Signale
- `canonical` auf jeder Seite, selbstreferenzierend, absolute URL; Parameter-/Filterseiten auf die Hauptversion.
- XML-Sitemap: nur indexierbare 200-Seiten mit Canonical auf sich selbst, `lastmod` echt, automatisch generiert.
- Mehrsprachig/mehrere Länder: `hreflang` gegenseitig und mit `x-default`; `lang` am `<html>`.
- Paginierung und Facetten: crawlbare Links, keine endlosen Parameter-Kombinationen im Index.

## 3. Performance und Core Web Vitals
Ziele (75. Perzentil, mobil): **LCP ≤ 2,5 s**, **INP ≤ 200 ms**, **CLS ≤ 0,1**.
- LCP: Hero-Bild priorisieren (`fetchpriority="high"`, kein Lazy Loading), Bildgrößen/Formate, Server-Antwortzeit, render-blockierendes CSS/JS reduzieren, Schriften selbst hosten mit `font-display: swap` und Preload.
- INP: lange Tasks aufteilen, Drittanbieter-Skripte (Tracking, Chat) verzögern, Hydration reduzieren.
- CLS: `width`/`height` bzw. `aspect-ratio` für Medien, Platz für Banner/Embeds reservieren.
- Messen: Felddaten (CrUX/Search Console) vor Labordaten. Mit DataForSEO-MCP: `on_page_lighthouse` – **nur Desktop**, mobile Werte (die für das Ranking zählen) separat über PageSpeed Insights prüfen oder als offen markieren. Neue Seiten haben noch keine CrUX-Felddaten.

## 4. WordPress-Spezifisches
- Autorenarchive (`/author/<login>/`) bei Ein-Personen-Seiten deaktivieren oder auf `noindex`; sie verraten zudem den Login-Namen.
- Menülinks auf `?page_id=…` durch Permalinks ersetzen.
- Anhangseiten (Attachment-URLs) auf die Datei bzw. Elternseite umleiten (Rank Math/Yoast-Einstellung).
- Pflichtseiten wie Impressum/Datenschutz dürfen indexiert sein oder `noindex` haben; beides ist ok, nur konsequent.

## 5. Relaunch/Migration
Vorher: alle alten URLs erfassen (Sitemap, Crawl, Analytics, Backlinks), 1:1-Weiterleitungsplan, Rankings sichern. Nachher: 404-Monitoring, Sitemap neu einreichen, Search Console beobachten.

## Ausgabe
Priorisierte Liste (Blocker → Wichtig → Feinschliff) mit Fundstelle und konkretem Fix im Code des Projekts. Fixes nach Zustimmung direkt umsetzen.
