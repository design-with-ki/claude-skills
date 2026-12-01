---
name: seo-blog-writer
description: Schreibt belegte SEO-Blogartikel, Ratgeber und Fachartikel im Ton der Marke, auf Deutsch (oder Englisch) – mit Keyword-Check, Gliederung zur Freigabe, direkten Antworten für KI-Suche, Quellen, internen Links, FAQ und Meta-Daten. Use for Blogartikel, Ratgeber, Fachbeitrag, SEO-Text für den Blog, "schreib einen Artikel zu …", content that should rank in Google or AI search. Nicht für Landingpages oder UI-Texte (dafür landing-page-design bzw. better-writing).
---

# SEO-Blogartikel schreiben

Ergebnis: ein Artikel, der eine konkrete Suchanfrage besser beantwortet als die aktuellen Top-Ergebnisse, nachweislich stimmt, nach der Marke klingt und von Google wie von KI-Suchen leicht zitiert werden kann.

## 0. Was ich vom Nutzer brauche
Fehlt etwas, kurz nachfragen; was schon bekannt ist, nur bestätigen.
- **Thema und Ziel-Keyword**, Zielland/Sprache, **du oder Sie**.
- **Ziel des Artikels:** Was soll der Leser danach tun (Termin, Anfrage, Newsletter …)?
- **Tonalität:** Styleguide, Beispieltexte oder die Website. Ohne Vorgabe 2–3 Seiten der Website lesen und ein kurzes Stimmprofil erstellen (siehe [stimmprofil.md](stimmprofil.md)), vom Nutzer bestätigen lassen.
- **Eigene Erfahrung:** Projekte, Zahlen, Kundenbeispiele, Fotos. Das ist der Teil, den kein Wettbewerber kopieren kann – aktiv danach fragen.

## 1. Keyword und Suchintention prüfen
- Mit `seo-keyword-research` bzw. DataForSEO: Suchvolumen, Intention, verwandte Fragen. Hat das Keyword kein messbares Volumen, eine bessere Variante vorschlagen. Lange Fragen („was kostet eine website für handwerker“) haben oft kein Volumen: dann das gesuchte Kopf-Keyword („was kostet eine website“) als Hauptkeyword nehmen und die Zielgruppe als Blickwinkel.
- **Keine Kannibalisierung:** Keywords mit Kaufabsicht („website für handwerker“) gehören auf die Leistungsseite. Der Artikel zielt auf die Informationsfrage und verlinkt auf die Leistungsseite.
- Aktuelle SERP ansehen (`serp_organic_live_advanced`; läuft gelegentlich in Zeitüberschreitungen, dann Websuche nutzen): Welche Formate ranken (Ratgeber, Liste, Vergleich)? Welche Fragen bleiben offen? „Ähnliche Fragen“ sammeln.
- Daraus den **Blickwinkel** ableiten: Was bietet unser Artikel, das die Top 5 nicht haben?

## 2. Material sammeln
- **Quellen:** 5–12 belastbare Belege (bei Bedarf über einen Hilfsagenten lesen lassen, der Zahlen wörtlich mit URL und Datum zurückmeldet) – Studien, offizielle Dokumentation, Behörden/Verbände, Fachmedien; möglichst aktuell. Pro Quelle notieren, welche Aussage sie stützt. Nur Quellen verwenden, die tatsächlich geöffnet und gelesen wurden. Ältere Zahlen mit Jahr nennen („laut Bitkom-Umfrage von 2022“). Bei Rechtsthemen nur sagen, was die Quelle wirklich sagt; Offenes als offen kennzeichnen.
- **Interne Links:** Sitemap lesen (oft Index mit `page-sitemap.xml`/`post-sitemap.xml`; bei Blockade WebFetch oder DataForSEO). 3–6 thematisch passende Seiten auswählen, besonders die Leistungsseite, auf die der Artikel einzahlen soll.

## 3. Gliederung zur Freigabe
Vor dem Schreiben vorlegen und auf OK warten:
- Arbeitstitel, Suchintention in 2 Sätzen, Blickwinkel
- Kurzfassung (3–4 Sätze), die oben im Artikel steht
- H2/H3-Struktur; markieren, welche H2 als Frage mit Direktantwort gebaut werden
- Quellenplan (Aussage → Quelle → Abschnitt) und Linkplan (Zielseite → Ankertext → Abschnitt)
- wo die eigene Erfahrung einfließt
- 4–6 FAQ-Fragen

## 4. Schreiben – Regeln
1. **Kurzfassung zuerst.** Direkt unter der H1 ein kurzer Absatz, der die Frage beantwortet und die wichtigste Empfehlung nennt. Wer nur ihn liest, hat das Wesentliche.
2. **Direktantworten.** Bei etwa der Hälfte der H2: Überschrift als echte Nutzerfrage, darunter 2–3 Sätze (ca. 40–60 Wörter), die für sich allein verständlich sind und die Frage vollständig beantworten. Danach vertiefen. Die übrigen H2 als klare Handlungs- oder Nutzen-Überschriften.
3. **Jede Zahl, jede Tatsachenbehauptung mit Quelle** als Link auf dem passenden Satzteil („laut [Bitkom-Studie 2026](…)“), nie „hier“. Quellen über den Text verteilen. Nichts wörtlich übernehmen, alles in eigenen Worten.
4. **Interne Links** im Fließtext mit beschreibendem Ankertext, dort wo sie dem Leser weiterhelfen; der wichtigste Link (Leistungsseite) im ersten Drittel und im Schluss.
5. **Verständlich schreiben (Deutsch):** Sätze im Schnitt unter 15–18 Wörtern, Verb früh, kein Nominalstil („wir prüfen“ statt „die Durchführung einer Prüfung erfolgt“), Fachwörter beim ersten Auftreten erklären, Absätze mit 2–4 Sätzen, Aktiv statt Passiv. Ziel: Flesch-DE (Amstad) ≥ 60. Englisch: Flesch Reading Ease 60–70.
6. **Ton der Marke** durchhalten: Anrede, Wortwahl, Satzrhythmus, verbotene Wörter laut Stimmprofil.
7. **Erfahrung zeigen:** eigene Beispiele in der Ich- oder Wir-Form, konkret mit Ergebnis („Bei einem Dachdecker aus Oberursel haben wir …“). Keine erfundenen Fälle, Zahlen oder Preise des Kunden. Fehlt das Material, eine deutlich sichtbare Lücke lassen: `[EIGENE ERFAHRUNG EINSETZEN: …]` mit einer Frage, was dort hingehört. Marktpreise nur aus Quellen, eigene Preise nur vom Nutzer.
8. **Keine typischen KI-Floskeln:** kein „In der heutigen digitalen Welt“, „Tauchen wir ein“, „Fazit: Es kommt darauf an“. Gedankenstriche wie im Deutschen üblich: Halbgeviertstrich mit Leerzeichen ( – ), sparsam eingesetzt; keine englischen Geviertstriche (—). Will der Nutzer keine Striche, durch Komma, Doppelpunkt oder zwei Sätze ersetzen.
9. **Keyword natürlich:** in H1, in der Kurzfassung bzw. den ersten 100 Wörtern, in 1–2 H2 und in der URL. Synonyme und verwandte Begriffe statt Wiederholung.
10. **Schluss mit Handlung:** 2–3 Kernaussagen und ein konkreter nächster Schritt passend zum Ziel des Artikels.

## 5. Aufbau
```
# H1 mit Keyword
Kurzfassung (3–4 Sätze)
Einleitung (Problem des Lesers, was er hier lernt)
## H2 als Frage → Direktantwort → Vertiefung (### H3 bei Bedarf)
## H2 als Handlung/Nutzen
… (4–7 H2 je nach Umfang)
## Fazit / nächster Schritt
## Häufige Fragen
### Frage 1 … (je 2–4 Sätze, für sich verständlich)
```
Länge nach Suchintention und Wettbewerb, nicht nach Vorgabe; typisch 1.200–2.000 Wörter.

## 6. Lieferung
- Artikel als **Markdown** (für jedes CMS) und als **HTML** mit sauberer Semantik.
- **Meta-Title** (50–60 Zeichen, Keyword vorn) und **Meta-Description** (120–155 Zeichen, Nutzen + Handlung) – Zeichen per Skript zählen, nicht schätzen; nichts versprechen, was der Artikel nicht enthält (z. B. „mit Checkliste“), Vorschlag für den **URL-Slug**, **Alt-Texte** für vorgeschlagene Bilder.
- **Strukturierte Daten:** `Article`/`BlogPosting` (Autor als Person mit Profilseite, Datum) und `FAQPage` als JSON-LD. Hinweis: FAQ-Rich-Results zeigt Google seit 2023 kaum noch an, für KI-Suche bleibt es sinnvoll. Nutzt die Seite Rank Math/Yoast, deren FAQ-Block verwenden statt eigenem JSON-LD, damit nichts doppelt ist. Details: `seo-schema-markup`.
- Kurzer Prüfbericht: Wortzahl, Lesbarkeit, Anzahl Quellen und interne Links, Keyword-Daten mit Datum, offene Platzhalter. Lesbarkeit mit `python3 scripts/lesbarkeit.py artikel.md <domain>` messen; liegt Flesch-DE unter 60, die längsten Sätze und Wörter aus der Ausgabe vereinfachen.
- Begleitdatei mit Keyword-Tabelle, Stimmprofil, Quellenliste und Prüfbericht, damit der Nutzer die Entscheidungen nachvollziehen kann.

## 7. Prüfliste vor Abgabe
- [ ] Keyword mit Daten geprüft (oder als ungeprüft gekennzeichnet)
- [ ] Kurzfassung oben, Direktantworten bei etwa der Hälfte der H2
- [ ] Jede Zahl/Behauptung mit gelesener Quelle verlinkt
- [ ] 3–6 interne Links, Leistungsseite verlinkt
- [ ] Ton, Anrede, Lesbarkeit passen
- [ ] Eigene Erfahrung eingebaut oder als sichtbarer Platzhalter markiert
- [ ] Keine Kannibalisierung mit bestehenden Leistungsseiten
- [ ] FAQ, Meta-Daten, Slug, Schema geliefert
