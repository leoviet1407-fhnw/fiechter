# SEO-Analyse & Keyword-Plan – Fiechter Uhren & Bijouterie (fiechter.ch)

*Stand: 18.12.2026 · Basis: Crawl aller 14 Seiten von fiechter.ch, Websuche, Prüfung von robots.txt/Sitemap*

---

## 1. Kurzfassung: Warum man Fiechter bei Google nicht findet

**Die Website sagt Google aktiv, dass sie nicht in den Suchergebnissen erscheinen soll.**

Alle 14 geprüften Seiten (Startseite, Uhren, Longines, Rado, Tissot, Certina, QLOCKTWO, Schmuck, Verlobungsringe, Trauringe, Dienstleistungen, Kontakt, Geschichte, News) enthalten:

```html
<meta name='robots' content='noindex, nofollow' />
```

Das ist typisch für die WordPress-Einstellung **Einstellungen → Lesen → «Suchmaschinen davon abhalten, diese Website zu indexieren»**, die beim Aufbau einer Website oft aktiviert und danach vergessen wird. Solange sie aktiv ist, kann die Seite für **keinen** Suchbegriff ranken: nicht für «Fiechter», nicht für «Uhren Zürich Oerlikon», nicht für «Longines Zürich».

Das bestätigt die Websuche. Bei einer Suche nach «Fiechter Uhren Bijouterie Zürich Oerlikon» und sogar nach «fiechter.ch» erscheinen nur Drittseiten (zuri.net, local.ch, der Longines Store-Locator, andere Firmen namens Fiechter), **nie fiechter.ch selbst**.

> **Sofortmassnahme (5 Minuten, grösster Hebel):** In WordPress das Häkchen bei «Suchmaschinen davon abhalten …» entfernen. Danach die Website in der Google Search Console anmelden und die Sitemap einreichen.

---

## 2. Technische und On-Page-Befunde (aktuelle Website)

| # | Problem | Wo | Auswirkung | Priorität |
|---|---|---|---|---|
| 1 | `noindex, nofollow` auf allen Seiten | Ganze Website | Website wird nicht indexiert, also keine Rankings | 🔴 Kritisch |
| 2 | Keine XML-Sitemap (`/wp-sitemap.xml` gibt 404), robots.txt verweist auf keine Sitemap | Technik | Google findet die Unterseiten schlechter | 🔴 Hoch |
| 3 | Sprache als `lang="en-US"` deklariert, obwohl die Inhalte deutsch sind | Alle Seiten | Falsches Sprach-/Ländersignal für die Schweiz | 🟠 Hoch |
| 4 | **Keine Meta-Description** auf irgendeiner Seite | Alle Seiten | Google erzeugt Snippets selbst, die Klickrate sinkt | 🟠 Hoch |
| 5 | Title der Startseite lautet nur «Fiechter», Unterseiten «DIENSTLEISTUNGEN – Fiechter» usw. | Alle Seiten | Keine Keywords (Uhren, Schmuck, Zürich, Oerlikon, Markennamen) | 🟠 Hoch |
| 6 | Startseite hat **keine H1**. Markenseiten haben englische Slogans als H1 («Elegance is an attitude», «Focus forward», «Count on me», «Master of Materials») | Startseite, Markenseiten | Die wichtigste Überschrift enthält kein Keyword | 🟠 Hoch |
| 7 | Fehlende Alt-Texte: 45 von 59 Bildern auf der Startseite, 100 % auf fast allen Unterseiten | Alle Seiten | Keine Sichtbarkeit in der Google-Bildersuche, schlechte Barrierefreiheit | 🟡 Mittel |
| 8 | Kein LocalBusiness-/JewelryStore-Schema (Adresse, Öffnungszeiten, Marken) | Technik | Schwächere lokale Signale und Rich Results | 🟡 Mittel |
| 9 | Keine Open-Graph-Tags | Alle Seiten | Unschöne Vorschau beim Teilen auf WhatsApp/Facebook | 🟡 Mittel |
| 10 | Die angezeigte E-Mail «info@ﬁechter.ch» enthält eine **Ligatur «ﬁ»** (ein einzelnes Zeichen). Wer die Adresse kopiert, erhält eine ungültige Adresse | Footer | Verlorene Anfragen. Ein Rezensent auf zuri.net beklagt, keine E-Mail gefunden zu haben | 🟠 Hoch |
| 11 | Instagram-Link zeigt auf «#», Facebook ist nicht verlinkt | Footer | Fehlende Social-Signale, wirkt unfertig | 🟡 Mittel |
| 12 | Tippfehler in den Markentexten: «edeutend», «usserst», «ingezogen», «ufrecht», «nternehmensanfängen», «estehenden», «Cetrix», «Eearth» | Longines, Rado, QLOCKTWO | Wirkt unprofessionell (E-E-A-T) | 🟡 Mittel |
| 13 | Veraltete Angabe «bald 60-jährige Firmengeschichte» (gegründet 1960, also 66 Jahre) | Geschichte | Glaubwürdigkeit | 🟢 Niedrig |
| 14 | Kein Online-Termin bzw. Formular, nur «Besuchen Sie uns» | Verlobungs-/Trauringe | Weniger Anfragen (Conversion) | 🟠 Hoch |
| 15 | Cookie-Banner «Wenn Sie diese Seite weiter nutzen …» ohne echte Auswahl | Ganze Website | Datenschutz (revDSG/DSGVO) prüfen lassen | 🟡 Mittel |
| 16 | Markenseiten verlinken vor allem extern (longines.ch, rado.ch …) und kaum intern | Markenseiten | Besucher verlassen die Website | 🟡 Mittel |

---

## 3. Sichtbarkeit und Wettbewerb

**Hinweis zur Messbarkeit:** Echte Google.ch-Rankings und Suchvolumen konnte ich nicht messen. Es ist kein Keyword-Tool verbunden (Ahrefs oder DataForSEO müssten erst autorisiert werden), es gibt keinen Zugriff auf die Search Console, und die Websuche läuft nicht über google.ch. Wegen des `noindex` kann fiechter.ch derzeit aber faktisch für keinen Begriff ranken. Die Rankings liegen damit bei «nicht vorhanden».

**Wer stattdessen gefunden wird** (aus der Websuche zu den Kernbegriffen):

| Suchanfrage | Was erscheint | Bedeutung für Fiechter |
|---|---|---|
| «Fiechter Uhren Bijouterie Zürich Oerlikon» | zuri.net (4.4 ★ / 125 Bewertungen), local.ch, Longines Store-Locator | Die eigene Marke wird von Verzeichnissen besetzt |
| «fiechter.ch» | andere Firmen namens Fiechter (Treuhand, Consulting, Architekten), Wikipedia | Namensverwechslung, deshalb Brand-SEO nötig |
| «Longines Zürich» (Händlersuche) | Bucherer, Jenni Uhren, Bourquin, Heinicke, Galli, Fiechter (nur über den Longines-Locator) | Der Longines-Eintrag ist ein wertvoller Backlink |
| «Uhren Schmuck Zürich Oerlikon» | Fiechter auf zuri.net, Galli, Dörnberger | Lokale Nachfrage ist da, die eigene Website fehlt |
| «MEISTER Trauringe Zürich» | MEISTER-Store Limmatquai, **Galli** (mit eigenen MEISTER-Produktseiten), Meister 1881 | Galli rankt mit genau dem Thema, in dem Fiechter Premium-Partner ist |

**Wichtigster Wettbewerber online:** Galli Uhren Bijouterie (Theaterstrasse 16, Bellevue). Galli führt ebenfalls Longines, Tissot und MEISTER und hat indexierte Produktseiten pro Marke und Ring. Die neue Fiechter-Website ist so strukturiert, dass sie genau diese Themen besetzt.

---

## 4. Keyword-Plan (Zuordnung Keyword → Seite)

Ohne Volumendaten, priorisiert nach Kaufabsicht und lokalem Bezug. Die Volumen sollten vor dem Livegang mit dem Google Keyword Planner oder Ahrefs (Land: Schweiz, Sprache: Deutsch) ergänzt werden.

| Cluster | Hauptkeyword | Weitere Keywords | Zielseite (neu) | Priorität |
|---|---|---|---|---|
| Marke | Fiechter Uhren Zürich | Fiechter Bijouterie, Fiechter Oerlikon, Fiechter Edisonstrasse | `/` | 🔴 |
| Lokal allgemein | Uhren Zürich Oerlikon | Juwelier Oerlikon, Bijouterie Zürich Oerlikon, Uhrengeschäft Zürich Nord, Schmuck Oerlikon | `/`, `/uhren/` | 🔴 |
| Longines | Longines Zürich | Longines Händler Zürich, Longines Master Collection, Longines Conquest, Longines DolceVita, La Grande Classique | `/uhren/longines/` | 🔴 |
| Rado | Rado Uhren Zürich | Rado Captain Cook, Rado Centrix, Rado True Square, Rado Keramikuhr | `/uhren/rado/` | 🟠 |
| Tissot | Tissot Zürich | Tissot PRX kaufen, Tissot Ballade, Tissot Damenuhr, Tissot T-Touch | `/uhren/tissot/` | 🟠 |
| Certina | Certina Zürich | Certina DS Action, Certina DS Action Lady, Certina Taucheruhr | `/uhren/certina/` | 🟡 |
| QLOCKTWO | QLOCKTWO Zürich | QLOCKTWO kaufen Schweiz, Wortuhr, QLOCKTWO EARTH | `/uhren/qlocktwo/` | 🟡 |
| Verlobungsringe | Verlobungsringe Zürich | Verlobungsring kaufen Zürich, Verlobungsring Platin, Verlobungsring Gelbgold, Antragsring, MEISTER Verlobungsring | `/schmuck/verlobungsringe/` | 🔴 |
| Trauringe | Trauringe Zürich | Eheringe Zürich, MEISTER Trauringe, Trauringe gravieren, Trauringe Platin | `/schmuck/trauringe/` | 🔴 |
| Memoire | Memoirering | Memoirering Diamant, Geschenk Hochzeitstag Ring | `/schmuck/trauringe/#memoire` | 🟢 |
| Service | Batteriewechsel Uhr Zürich Oerlikon | Uhrenreparatur Zürich, Uhrmacher Oerlikon, Lederarmband Uhr wechseln | `/service/` | 🟠 |
| Service | Goldschmied Zürich Oerlikon | Ring vergrössern / verkleinern, Kette reparieren, Perlenkette knüpfen | `/service/` | 🟠 |
| Ankauf | Altgold verkaufen Zürich | Goldankauf Oerlikon, Altgold Tageskurs | `/service/` | 🟡 |
| Geschenk | Gutschein Schmuck Zürich | Uhr verschenken, Geschenkgutschein Juwelier | `/service/` | 🟢 |

**Lokale Modifikatoren**, die konsequent im Text verwendet werden: *Zürich, Zürich-Oerlikon, Oerlikon, Zürich-Nord, 8050*, dazu Nachbarorte (Schwamendingen, Seebach, Affoltern, Wallisellen, Opfikon) im Schema `areaServed`.

---

## 5. Was die neue Website (Mockup) bereits löst

Ordner: `website/` (statisch, erzeugt mit `python3 build.py`)

- ✅ `index, follow` auf allen Seiten, `robots.txt` mit Sitemap-Verweis, `sitemap.xml` mit allen 15 URLs
- ✅ `lang="de-CH"`, Canonical-URL pro Seite
- ✅ Eigener Title (≤ 70 Zeichen) und eigene Meta-Description (≤ 165 Zeichen) pro Seite, mit Keyword + Ort + Marke
- ✅ Genau **eine H1 pro Seite** mit Keyword, z. B. «Longines Uhren in Zürich-Oerlikon» oder «Verlobungsringe in Zürich-Oerlikon»
- ✅ **Alt-Texte auf allen Bildern** (Modellname + Referenznummer, wo bekannt)
- ✅ Strukturierte Daten: `JewelryStore` (Adresse, Telefon, Öffnungszeiten, Marken, Gründungsjahr 1960, Einzugsgebiet), `BreadcrumbList`, `FAQPage` (Startseite, Markenseiten, Ringe)
- ✅ Open-Graph-/Social-Tags
- ✅ Klare URL-Struktur: `/uhren/longines/`, `/schmuck/verlobungsringe/` … sowie `.htaccess` mit 301-Weiterleitungen von allen alten URLs
- ✅ Interne Verlinkung: Marken ↔ Uhren-Übersicht ↔ Service, Verlobungsringe ↔ Trauringe
- ✅ «Termin vereinbaren» auf jeder Seite (Header-Button und CTA-Band), dazu ein Terminformular auf `/kontakt/#termin`
- ✅ E-Mail ohne Ligatur, klickbares Telefon (`tel:`), Link «Route planen»
- ✅ Tippfehler korrigiert, Firmengeschichte aktualisiert
- ✅ Mobil optimiert (geprüft mit 375 px Breite), keine externen Schriften oder Tracker

---

## 6. Checkliste für den Livegang

**Woche 1 – kritisch**
1. ☐ WordPress: «Suchmaschinen davon abhalten» **deaktivieren** (bzw. die neue Website ohne `noindex` live schalten)
2. ☐ Google Search Console einrichten (Domain-Property `fiechter.ch`), `sitemap.xml` einreichen, Startseite und Ringseiten über «URL-Prüfung → Indexierung beantragen» anstossen
3. ☐ Bing Webmaster Tools einrichten (Import aus der Search Console)
4. ☐ 301-Weiterleitungen aktivieren (`.htaccess` bzw. das WordPress-Plugin «Redirection»)

**Woche 2–4 – lokal**

5. ☐ **Google Unternehmensprofil** prüfen bzw. beanspruchen: Kategorie «Juwelier» plus «Uhrengeschäft»; Website-Link auf fiechter.ch; Öffnungszeiten; Marken als Produkte; Fotos von Laden und Schaufenster; Link «Termin buchen» auf `/kontakt/#termin`
6. ☐ Bewertungen aktiv einholen (QR-Code an der Kasse). Auf zuri.net hat Fiechter bereits 4.4 ★ aus 125 Bewertungen, die Grundlage ist also gut
7. ☐ NAP-Konsistenz (Name, Adresse, Telefon) auf local.ch, search.ch, zuri.net, Apple Maps und Bing Places, jeweils mit Link auf fiechter.ch
8. ☐ **Händler-Locator-Backlinks** prüfen: Longines (Store-ID 17002), Rado, Tissot, Certina, QLOCKTWO und die MEISTER Fachhändlersuche. Überall soll die Website-URL fiechter.ch hinterlegt sein. Das sind die stärksten verfügbaren Backlinks

**Laufend**

9. ☐ Instagram-Profil verlinken (aktuell «#») oder den Link entfernen
10. ☐ Neue Modelle und Aktionen (z. B. «Verlobungsring-Aktion») als News-Beiträge mit Keyword im Titel veröffentlichen
11. ☐ Nach 4–6 Wochen in der Search Console prüfen: indexierte Seiten, Impressionen für «Fiechter», «Uhren Oerlikon», «Verlobungsringe Zürich»

---

## 7. Hinweise zu den Bildern

- **MEISTER, Tissot und QLOCKTWO**: Die offiziellen Bilder liegen lokal unter `website/images/`.
- **Longines, Rado und Certina** blockieren automatisierte Downloads. Im Mockup werden diese Bilder deshalb direkt von den offiziellen Bildservern der Marken geladen («Hotlinking»). **Vor dem Livegang** sollten die Bilder über die Händlerportale der Marken (z. B. Swatch Group Retailer-Portal / Brand-Mediathek) heruntergeladen und selbst gehostet werden. Die Brand-CDNs können URLs jederzeit ändern oder externe Einbindungen sperren.
- Jedes Bild hat einen beschreibenden Dateinamen und Alt-Text (gut für die Google-Bildersuche).
- Bildnachweise («© Longines» usw.) stehen unter den jeweiligen Galerien.

---

### Quellen der Websuche
- [zuri.net – Fiechter Uhren Bijouterie](https://zuri.net/de/zurich/shopping/fiechter-uhren-bijouterie-4453.htm)
- [Longines Store-Locator – Fiechter Zürich](https://www.longines.com/de/store/id/fiechter-zurich-17002)
- [local.ch – Fiechter](https://www.local.ch/d/lTJuXugg4N-wc4XzqZrQQQ)
- [Galli Uhren Bijouterie](https://galli.ch/en)
- [Galli – MEISTER Trauringe](https://galli.ch/en/schmuck/meister/trauringe/112-8857)
- [local.ch – MEISTER Trauringe und Schmuck, Limmatquai](https://www.local.ch/en/d/zurich/8001/jewellers-shop/meister-trauringe-und-schmuck-CJpMOzO5ChsSj3-LDUAr_w)
- [zuerich.com – Meister 1881](https://www.zuerich.com/de/besuchen/shopping/meister-1881)
