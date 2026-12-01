---
name: seo-schema-markup
description: Erstellt und prüft strukturierte Daten (Schema.org als JSON-LD) für Rich Results, z. B. Organization, LocalBusiness, Product, Article, FAQPage, BreadcrumbList, Event. Use for Schema.org, JSON-LD, structured data, Rich Snippets, Google-Sternebewertung im Suchergebnis.
---

# Strukturierte Daten (Schema.org)

## Regeln
- Immer **JSON-LD** im `<head>` oder am Ende von `<body>`, kein Microdata.
- Nur auszeichnen, was **sichtbar auf der Seite** steht. Keine erfundenen Bewertungen, Preise oder Öffnungszeiten.
- Ein Typ pro Zweck; mehrere Entitäten über `@graph` mit `@id` verknüpfen (z. B. `#organization`, `#website`).
- Werte aus der Datenquelle (CMS, Props) generieren, nicht hart codieren, wenn sich Inhalte ändern.
- Pflicht- und empfohlene Felder laut Google Search Central für Rich Results beachten, nicht nur Schema.org.

## Typen nach Seitentyp
| Seite | Typ(en) |
|---|---|
| Startseite | `Organization` (oder `LocalBusiness`-Untertyp), `WebSite` |
| Lokales Geschäft | `LocalBusiness`-Untertyp (z. B. `Dentist`, `Restaurant`) mit `address`, `geo`, `openingHoursSpecification`, `telephone` |
| Blog/News | `Article`/`BlogPosting` mit `author` (Person mit `url`), `datePublished`, `dateModified`, `image` |
| Produkt | `Product` mit `offers` (`price`, `priceCurrency`, `availability`), `aggregateRating` nur bei echten Bewertungen |
| Unterseiten | `BreadcrumbList` |
| Veranstaltung | `Event` mit `startDate`, `location`, `eventStatus` |
| FAQ | `FAQPage` – Google zeigt FAQ-Rich-Results seit 2023 nur noch für wenige autoritative Seiten; trotzdem nützlich für KI-Suche (AEO), aber keine Rich-Result-Erwartung wecken |

## Typische Fehler aus SEO-Plugins (WordPress: Rank Math, Yoast)
- Startseite oder Leistungsseiten als `Article` ausgezeichnet (Standard-Schema für „Beiträge“ auf Seiten übertragen). Für Dienstleister richtig: `ProfessionalService`/`LocalBusiness` bzw. `Service`, im Plugin den Schema-Typ der Seite ändern.
- `Organization` ohne `address`, `telephone`, `areaServed`, `sameAs` (Google-Profil, LinkedIn …), obwohl die Daten im Impressum stehen.
- `Person` mit Login-Namen in der URL (`/author/<login>/`) und Gravatar statt echtem Foto.
- `SearchAction` (Sitelinks-Suchfeld) ohne funktionierende Suche – entfernen.
- Logo nur als 150×150-Thumbnail; Google empfiehlt mind. 112×112, besser das Original-Logo.

## Ablauf
1. Seitentypen im Projekt bestimmen und bestehendes Markup finden (`application/ld+json` suchen). Bei live Seiten ohne Code-Zugriff: DataForSEO `on_page_instant_pages` mit `custom_js` (siehe `seo-onpage-audit`) liest das JSON-LD aus.
2. Fehlendes oder fehlerhaftes Markup als Komponente/Template umsetzen (z. B. `<JsonLd data={...} />`, bei Next.js im `head`/Metadata).
3. Validieren: JSON syntaktisch prüfen, dann den Nutzer auf den Rich-Results-Test (search.google.com/test/rich-results) und validator.schema.org hinweisen bzw. selbst testen, wenn ein Browser verfügbar ist.
4. Kurz berichten: welche Seiten welches Markup haben, was noch fehlt.

## Beispiel `@graph` (Startseite, lokales Unternehmen)
```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "LocalBusiness",
      "@id": "https://example.de/#organization",
      "name": "Beispiel GmbH",
      "url": "https://example.de/",
      "logo": "https://example.de/logo.png",
      "telephone": "+49 30 1234567",
      "address": {
        "@type": "PostalAddress",
        "streetAddress": "Musterstraße 1",
        "postalCode": "10115",
        "addressLocality": "Berlin",
        "addressCountry": "DE"
      }
    },
    {
      "@type": "WebSite",
      "@id": "https://example.de/#website",
      "url": "https://example.de/",
      "name": "Beispiel GmbH",
      "inLanguage": "de-DE",
      "publisher": { "@id": "https://example.de/#organization" }
    }
  ]
}
```
