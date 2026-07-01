# LUX Gin Bar & Distillery — Content Map
**Step 2 · Estrazione contenuti** · Sistema Pappagallo
Fonte: `https://www.luxdistillery.it` · Estratto: 30/06/2026 · Metodo: fetch HTML reale (markdown extraction)

---

## 0. Sintesi metodologica

| | |
|---|---|
| Pagine di contenuto estratte | **11** (HTML reale) |
| Pagine sistema documentate | 4 (carrello, pagamento, mio-account, archivi tag) |
| Limite incontrato | Solo la home `/` ha dato un blocco `robots` **transitorio** al primo tentativo, poi recuperata. Tutto il resto fetchato regolarmente. |
| Cosa NON è estraibile via fetch | Dimensioni in pixel delle immagini decorative `.png` di Elementor (filename senza suffisso dimensione) e resa visiva reale (colori/font/layout). → coperto dallo script in Appendice B. |

---

## 1. Stack tecnico — CONFERMATO da HTML

| Componente | Valore | Evidenza |
|---|---|---|
| CMS | **WordPress** | `wp-content/`, struttura |
| Page builder | **Elementor** (`meta-generator: Elementor 4.1.3`) | meta tag su ogni pagina |
| E-commerce | **WooCommerce** | `/prodotto/`, `/categoria-prodotto/`, `/carrello/`, `/pagamento/`, `/mio-account/`, `?add-to-cart=`, SKU, `og:type: drink` |
| Analytics | **MonsterInsights** (Google Analytics for WP) | `wp-content/plugins/google-analytics-for-wordpress/` + badge |
| Prenotazioni | **Booking Calendar** (wpbookingcalendar.com) | form sulla pagina esperienza, "Powered by Booking Calendar" |
| Cookie consent | Plugin GDPR — struttura categorie tipo **Cookiebot/CookieYes** (Necessary/Marketing/Analytics/Preferences/Unclassified) | banner identico su ogni pagina (vendor non identificabile con certezza dal solo markup) |
| Font | **Google Fonts** (Elementor: `google_font-enabled`, `font_display-swap`) | meta generator |
| Widget WhatsApp | floating button custom (`ioe-ping-scaled.gif`) | presente ovunque |
| Tema WP / hosting / CDN | **non determinabili** dal markup | — |

**Pubblicazione contenuti**: tutto creato/modificato **febbraio 2025** (`modified_time` 2025-02-xx su tutte le pagine). Sito recente.

---

## 2. ELEMENTI GLOBALI (identici su ogni pagina)

> Documentati una volta sola: header, footer, banner cookie, mini-cart e widget WhatsApp si ripetono su tutte le pagine.

### 2.1 Header / Navigazione
- **Logo** (link → `/`): `wp-content/uploads/2025/02/logo-colore.jpg` · type: logo
- **Voci menu** (testo esatto → destinazione):
  - `Shop` → `/negozio/`
  - `Prenota ora` → `/crea-il-tuo-london-dry-gin/`
  - `Servizi` → `/#servizi` (ancora home)
  - `Chi siamo` → `#chi_siamo` (ancora — ⚠ relativa, non `/#chi_siamo`: si rompe fuori dalla home)
  - `Contatti` → `/#contatti` (ancora home)
  - Icona account → `/mio-account/`

### 2.2 Footer
- Blocco contatti (testo): `Lux Bar & Distillery` · `Via Carlo Mayr 65 – 44121 Ferrara` · `P.I. 02050050380` · `C.A. FEX00144D` · `+39-3921996331` · `luxbar65@gmail.com`
- Link legali: `condizioni generali di vendita` → `/condizioni/` · `privacy` → `/privacy/`
- Link esterni: `www.responsibility.org` · `www.botrytisenoteca.it`
- Social: `Instagram` → instagram.com/LUXGINBAR_DISTILLERY (reale) · `Facebook` → facebook.com/ (⚠ **placeholder generico**) · `Twitter` → twitter.com/ (⚠ **placeholder generico**)
- `dove siamo` → `https://maps.app.goo.gl/1wfXr9KGa9P4RZWy5`

### 2.3 Banner cookie (micro-copy)
- Testo: "This website uses cookies for technical and other purposes… We'll assume you're ok with this, but you can opt-out if you wish."
- Bottoni: `Read More` · `Decline` · `Cookie Settings` · `Accept` · `Accept All` · `Save And Accept`
- Categorie: `Necessary` (Always Active) · `Marketing` · `Analytics` · `Preferences` · `Unclassified`

### 2.4 Mini-cart (drawer)
- `Il tuo carrello (articoli: 0)` · `Prodotti nel carrello` · `Subtotale €0.00`
- `Spedizione, imposte e sconti calcolati al momento del pagamento.`
- CTA: `Visualizza il mio carrello` → `/carrello/` · `Vai al pagamento` → `/pagamento/`

### 2.5 Widget WhatsApp
- Immagine: `wp-content/uploads/2025/02/ioe-ping-scaled.gif` · alt `WhatsApp us` · type: icon
- Testo: `WhatsApp us — Ti risponderemo al più presto`

---

## 3. PAGINE

### 3.1 — HOMEPAGE `/`
**Title**: `Viaggia nel cuore della distillazione di gin artigianale`
**Meta description**: "Vivi un'esperienza unica da Lux Bar & Distillery: crea il tuo Gin artigianale, scegli le botaniche e scopri il processo di distillazione. Prenota ora!"

#### TESTI
- **Headline (hero)**: `Viaggia nel cuore` / `della` / `distillazione artigianale` *(frammentata in 3 widget)*
- **Body hero**: "Immergiti nella nostra passione per il gin artigianale e scopri esperienze sensoriali che combinano creatività e tradizione per un viaggio indimenticabile, assapora i nostri Gin Tonic realizzati con i nostri gin artigianali ed esclusivi, avventurati nella distillazione: scegli le botaniche e crea il tuo London Dry Gin perfetto circondato dai tuoi amici."
- **Blocchi gin in evidenza** (H3 + sottotesto):
  1. `il Gin Ferrara!` — "Salvia, zucca violina, rosmarino e molto altro.." / "L'unico Creato, distillato e prodotto a Ferrara" / "Un London dry con i sapori della tradizione." → CTA `Acquista adesso` → `/negozio/`
  2. `il Gin SAENGWICHIEN!` — "Lemongrass, Galanga, cardamomo, limone, dragoncello e.." / "Una fusione di spezie Mediterranee e Asiatiche" / "Un London dry con il sapore di un Viaggio." → CTA `Acquista adesso` → `/negozio/`
  3. `il Gin BioZeroCinque!` — "Alga kombu, santoreggia, timo, origano, melissa e.." / "Odori di una passeggiata lungo le coste del Sud." / "Un Distilled dry con il sapore di Mare." → CTA `prenotalo adesso` → `/` ⚠ **rotta (punta alla home)**
  4. `il Gin GiBlu!` — "Un impiego diverso del Granchio Blu." / "Un Distilled dry Gin inusuale." → CTA `prenotalo adesso` → `/` ⚠ **rotta**
- **Sezione esperienza**: `IMMERGITI COME..` / `..MAI NESSUNO TI HA FATTO FARE!` → CTA `Info e Prezzi` → `/crea-il-tuo-london-dry-gin/`
- **Caroselli video** (3 etichette): `SIDA London Dry Gin` — "Gin artigianale: Fragole di Marsala e Mele di Ferrara" · `Degustazioni al Lux` · `Giardino delle Spezie — London Dry Gin`
- **Sezione valori**: `Assapora l'Arte deL␣L GIN con esperienze su MISURA` *(spezzata)* + "Offriamo una visione d'insieme sui nostri valori fondamentali e la nostra storia, mettendo in luce la passione e la dedizione che guidano il nostro successo e l'impegno verso l'artigianalità del gin." · `Gin artigianale d'eccellenza`
- **Gallery lavorazioni**: titolo `Gin Artigianali creati in piccoli Batch unici` — "Alcune delle nostre lavorazioni:"
- **Sezione "COSA OFFRIAMO"** (lista servizi, ancora `#servizi`):
  - Distillazioni su misura
  - Produzioni conto terzi
  - Gin per il tuo Locale
  - Creiamo il tuo gin durante la tua serata con amici
  - Ti aiutiamo nella realizzazione della tua Ricetta personale
  - Gin Tonic, Cocktails e i nostri vini selezionati da Andrea Lauducci → link `(enoteca Botrytis)` → botrytisenoteca.it
- **Sezione educativa "Un pò di chiarezza"** (H5 + body):
  - `London Dry Gin` — regole produzione, no zuccheri post-distillazione, min 37,5% vol, processo unico, no coloranti.
  - `Distilled Gin` — definizione normativa, alcole etilico ≥96% vol, ginepro predominante, min 37,5% vol.
  - `Gin` — definizione, aromatizzazione, termine «dry».
- **Sezione invito**: `Scopri l'universo del Gin.. ..entra nel LUX.`
- **Sezione `Chi Siamo`** (ancora `#chi_siamo`): "Il bar Lux nasce a Ferrara nel 2018 dalla volontà di **Michele Pierri** di creare un cocktail bar unico nel suo genere… nel 2019 partono i primi esperimenti… Michele crea la prima versione del Gin Ferrara… alambicco a bagnomaria creato artigianalmente, alcool di cereali di primissima qualità… distillare a bassa temperatura… I batch sono molto piccoli, max **50 bottiglie numerate**."
- **Refusi**: carattere orfano `c` nei blocchi Ferrara e Saengwichien.

#### MEDIA (in ordine d'apparizione)
| # | URL (`/wp-content/uploads/2025/02/…`) | Alt | Tipo | Dimensioni |
|---|---|---|---|---|
| 1 | `logo-colore.jpg` | LUX Gin Bar & Distillery | logo | (thumb 300×300) |
| 2 | `img-AhFhEVzYWEUdkp2twdX0LfTJ.png` | — | hero | n/d |
| 3 | `FERRARA-BOTT-NERO-GIF-806x1024.gif` | — | product (gif) | 806×1024 |
| 4 | `SAENG-NELLA-GIUNGLA-1024x585.gif` | — | scene (gif) | 1024×585 |
| 5 | `474799886_2165958630487886_…_n-819x1024.jpg` | — | product | 819×1024 |
| 6 | `GIBLU-VERTICALE-GIF-1-806x1024.gif` | — | product (gif) | 806×1024 |
| 7 | `49342055-19B4-48BE-B156-5485351FC0D1.jpg` | — | feature | n/d |
| 8 | `D97B5760-5436-4CEC-A44D-B9269F8145B9.jpg` | — | feature | n/d |
| 9 | `AQPxEz0Npn29_…-1.mp4` | (SIDA) | video | — |
| 10 | `AQPslVpxqb_…-1.mp4` | (Degustazioni) | video | — |
| 11 | `1dcbc2f2-77ef-40a2-b779-434600a93597.mp4` | (Giardino Spezie) | video | — |
| 12 | `434425937_938549347971898_…_n-768x1024.jpg` | — | section | 768×1024 |
| 13 | `297497986_1552952428455179_…_n-819x1024.jpg` | — | section | 819×1024 |
| 14–28 | **Gallery (15 gif bottiglie)** — vedi sotto | con alt SEO | gallery (gif) | thumb 640×480 → full 806×1024 |
| 29 | `IMG_4277_edited-700x1024.jpg` | — | service | 700×1024 |
| 30 | `ITGG4076-769x1024.jpeg` | — | service | 769×1024 |
| 31 | `476348502_1140618277765003_…_n-576x1024.jpg` | — | service | 576×1024 |
| 32 | `473801049_2161378454279237_…_n-1024x768.jpg` | — | service | 1024×768 |
| 33 | `IMG_4267_edited-754x1024.jpg` | — | service | 754×1024 |
| 34 | `46969461_614021112348320_…_n-819x1024.jpg` | — | service | 819×1024 |
| 35 | `img-E72KCBjyN58eTJZKKtuTX569.png` | — | decorative | n/d |
| 36 | `img-nnZv3KE2PCmc6HUP0TQRlIcw.png` | — | decorative | n/d |
| 37 | `img-1w0JOIX6mSh14Pee8K0zvxPp.png` | — | decorative | n/d |
| 38 | `475275254_2167727690310980_…_n-1024x768.jpg` | — | section | 1024×768 |
| 39 | `306263040_1579674162449672_…_n-819x1024.jpg` | — | chi siamo | 819×1024 |
| 40 | `IMG_4275_edited-1-1024x504.jpg` | — | chi siamo | 1024×504 |
| 41 | `IMG_4277_edited-1-700x1024.jpg` | — | chi siamo | 700×1024 |

**Gallery "lavorazioni" (15 gif, alt text SEO completo)** — file `…-BOTT-NERO-GIF…gif`:
`BELAAS` ("belaas london dry gin lago di como") · `BIO05` ("distilled gin artigianale alga kombu e botaniche mediterranee") · `ECUADOR` ("distilled gin tropicale con banana mango ananas e passion fruit") · `EPICUREO` ("epicureo london dry gin con pane di laterza e susine") · `FERRARA` ("ferrara london dry gin con zucca violina") · `GIARDINO delle SPEZIE` ("…mix di pepe e botaniche mediterranee") · `GIBLU` ("…con granchio blu un gin inusuale") · `GINAIKA 2022` ("edizione limitata festa della donna") · `LUX N3 INDIA` ("gin fruttato artigianale") · `LUX SUD` ("dedicato alla Puglia con foglie di ulivo…") · `NOSFERATU` ("…per Halloween 2024") · `PORTUALLO` ("london dry gin artigianale agrumato") · `SAENGWICHIEN` · `SAENGWICHIEN PINEAPPLE` · `SAENGWICHIEN YUZU`
> Nota: la gallery mostra **15 gin**, ma il negozio ne vende solo **5**. Gli altri 10 sono "lavorazioni" non in vendita online.

#### STRUTTURA (alto→basso)
1. Header/nav · 2. Hero (bg + headline + body) · 3. 4 blocchi gin in evidenza (Ferrara, Saengwichien, BioZeroCinque, GiBlu) · 4. Sezione esperienza "IMMERGITI COME.." · 5. 3 caroselli video · 6. Sezione valori "Assapora l'Arte" · 7. Gallery 15 lavorazioni · 8. **#servizi** "COSA OFFRIAMO" · 9. Sezione educativa "Un pò di chiarezza" (3 definizioni) · 10. Invito "entra nel LUX" · 11. **#chi_siamo** "Chi Siamo" (storia) · 12. Footer (+#contatti)

---

### 3.2 — CREA IL TUO LONDON DRY GIN `/crea-il-tuo-london-dry-gin/`
**Title**: "Crea il Tuo London Dry Gin: Un'Esperienza Unica e Indimenticabile"

#### TESTI
- **Headline**: `il Tuo London Dry Gin`
- **Body**: "Immagina di essere dietro al bancone di un elegante bar, circondato dai tuoi amici… creare il tuo gin perfetto. Un London Dry Gin, classico e intramontabile, ma con la tua firma… un distillato che racconta una storia unica—la tua."
- **Sotto-sezione `Un Viaggio nel Mondo del Gin`**: "Non è solo una serata di divertimento, è un'immersione totale nella cultura del gin… Sarai affiancato da esperti che ti guideranno passo dopo passo…"
- **Chiusura**: "Prenota il tuo posto e scopri il piacere di distillare il tuo gin!"
- **Tariffe** (testo esatto): "L'esperienza per 4 partecipanti dura 2 ore e costa **200€**, con un supplemento di **25€** per ogni partecipante aggiuntivo fino a un massimo di **8 persone**. Include l'uso esclusivo del Lux e comprende: tutto il materiale… un gin tonic Lux per persona… un aperitivo… la bottiglia di gin creata da voi… una bottiglia etichettata e contrassegnata del vostro gin. AGGIUNTE: Ogni bottiglia extra: **+ 50€**. (Tutti i prezzi sono comprensivi di IVA)"

#### MEDIA
| URL | Alt | Tipo | Dim |
|---|---|---|---|
| `476466548_1140618431098321_…_n.jpg` | — | hero | n/d |

#### MICRO-COPY (form prenotazione Booking Calendar)
- `Select date*` · `Caricamento in corso…` · legenda calendario: `Disponibile` / `Prenotato` / `In attesa` / `Parzialmente prenotato`
- `Select Time*` → opzioni `18:30-20:30`, `21:00-23:00`
- Campi: `First Name*` · `Last Name*` · `Email*` · `numero partecipanti*` (1–8) · `Phone` · `Details`
- Bottoni: `Successivo` · `Indietro`
- `Powered by Booking Calendar`

#### STRUTTURA
1. Header · 2. Headline + hero img · 3. Body narrativo · 4. "Un Viaggio nel Mondo del Gin" · 5. Tariffe · 6. **Form prenotazione (2 step: data/ora → dati)** · 7. Footer

---

### 3.3 — NEGOZIO `/negozio/`
**Breadcrumb**: Home / negozio · **H1**: `negozio` · "Visualizzazione di 5 risultati"

#### TESTI / MICRO-COPY
- Dropdown ordinamento: `Ordinamento predefinito` · `Popolarità` · `Valutazione media` · `Ordina in base al più recente` · `Prezzo: dal più economico` · `Prezzo: dal più caro`
- Per ogni card: titolo · prezzo `IVA inclusa` · CTA `Aggiungi al carrello`

#### Catalogo (5 prodotti)
| Prodotto | Prezzo | URL | ID Woo |
|---|---|---|---|
| ECUADOR Distilled Gin 70 cL | €49.00 | `/prodotto/gin-fruttato/` | 30 |
| LUX Ferrara London Dry Gin 70 cL | €50.00 | `/prodotto/gin-2/` | 29 |
| SAENGWICHIEN London Dry Gin 70 cl 40% alc/vol | €45.00 | `/prodotto/saengwichien-gin/` | (27?) |
| SAENGWICHIEN PINEAPPLE London Dry Gin 70cL | €49.00 | `/prodotto/gin/` | 28 |
| SAENGWICHIEN YUZU London Dry Gin 70cL | €49.00 | `/prodotto/saengwichien-yuzu-london-dry-gin-70cl/` | 26 |

#### MEDIA
Le thumbnail prodotto **non sono uscite con src diretto** nell'estrazione markdown della griglia (sono le stesse gif `…-BOTT-NERO-GIF…` delle schede). → cattura via script (Appendice B).

#### STRUTTURA
1. Header · 2. Breadcrumb · 3. H1 + contatore + dropdown ordinamento · 4. Griglia 5 prodotti · 5. Footer

> `/categoria-prodotto/luxgin/` è **funzionalmente identica** al negozio (tutti i 5 prodotti sono nella categoria "GIN ARTIGIANALI LUX"). Non ri-estratta.

---

### 3.4 — SCHEDE PRODOTTO (template + 5 schede)

**Template comune** — TESTI/MICRO-COPY:
- Breadcrumb: `Home / GIN ARTIGIANALI LUX / [nome]`
- Blocco acquisto: titolo (H1) · prezzo `IVA inclusa` · estratto · `[n] disponibili` · `[nome] quantità` · CTA `Aggiungi al carrello` · `SKU: …` · `Category: …`
- Tab: `Descrizione` / `Recensioni (0)`
- **Recensioni** (micro-copy): "Ancora non ci sono recensioni." · `Recensisci per primo "[nome]"` · `Annulla risposta` · "Il tuo indirizzo email non sarà pubblicato. I campi obbligatori sono contrassegnati *" · `La tua valutazione *` → opzioni `Valuta…` / `Perfetto` / `Buono` / `Sufficiente` / `Non male` / `Scarso` · `La tua recensione *` · `Nome *` · `Email *` · "Salva il mio nome, email e sito web in questo browser per la prossima volta che commento."
- `Prodotti correlati` (4 card)
- Immagine prodotto: thumb `…-BOTT-NERO-GIF…-600x762.gif` → full `…-BOTT-NERO-GIF….gif` · type: product (gif animata)

**Dati per scheda:**

| Prodotto | SKU | Stock | Img (gif) | Note |
|---|---|---|---|---|
| LUX Ferrara | `LUXB-011` | 6 | `FERRARA-BOTT-NERO-GIF-1` | — |
| SAENGWICHIEN base | `LUXB-006` | 6 | `SAENG-BOTT-NERO-GIF` | ⚠ doppia categoria (luxgin + **Senza categoria**); Tags: gin, gin tonic, london dry gin; `og:type: drink` |
| SAENGWICHIEN Pineapple | `LUXB-010` | 2 | `SAENG-PINEAPPLE-BOTT-NERO-GIF` | — |
| ECUADOR | `LUXB-012` | 35 | `ECUADOR-BOTT-NERO-GIF` | — |
| SAENGWICHIEN Yuzu | ⚠ **mancante** | 1 | `SAENG-YUZU-BOTT-NERO-GIF` | nessun SKU |

**Descrizioni (body copy completo):**
- **Ferrara**: "Gin creato in onore della città che ci ospita: Ferrara… zucca violina… salvia… rosmarino, finocchio e basilico esotico… macchia mediterranea. Le altre botaniche come pepe nero, coriandolo, camomilla e lime contribuiscono a donare freschezza e carattere."
- **Saengwichien base**: "**London Dry Gin artigianale Italiano.** … unisce la tradizione del London Dry Gin a un'innovativa miscela di botaniche esotiche e fresche… Il lemon grass e il limone donano una vivacità rinfrescante, mentre la galanga, il dragoncello e il cardamomo aggiungono profondità… Contenuto: **700 ml** Gradazione alcolica: **40% alc/vol**."
- **Pineapple**: "Ultimo arrivato della serie Saengwichien Gin, versione fruttata con note di ananas, un london dry Gin inusuale che conserva le caratteristiche tipiche del gin classico."
- **Ecuador**: "Distilled Gin / Fruttato Esotico / 40 % Alc/vol / 70 cl / botaniche: ginepro, coriandolo, ananas, passion fruit, mango, banana, limone.. / Gin fruttato dagli intensi profumi di frutta esotica e ginepro, morbido al palato e intenso nella miscelazione."
- **Yuzu**: "Versione agrumata del nostro Saengwichien gin, secco e leggermente agrumato trova apprezzamento in chi ricerca un gin classico con note agrumate."

#### STRUTTURA scheda
1. Header · 2. Breadcrumb · 3. Immagine prodotto + blocco acquisto · 4. Tab Descrizione/Recensioni · 5. Form recensione · 6. Prodotti correlati · 7. Footer

---

### 3.5 — PAGINE SISTEMA (dinamiche)
- **`/carrello/`** — `noindex`. H1 `Carrello`. Stati: `Il tuo carrello è attualmente vuoto!` + `Potresti essere interessato anche a…` + sezione `Novità in negozio` (4 prodotti con `Aggiungi al carrello` → `?add-to-cart=ID`). Nessun contenuto editoriale.
- **`/pagamento/`** (checkout) — dinamica, non estratta.
- **`/mio-account/`** — login/registrazione WooCommerce, dinamica.
- **Archivi**: `/categoria-prodotto/senza-categoria/`, `/tag-prodotto/gin/`, `/tag-prodotto/gin-tonic/`, `/tag-prodotto/london-dry-gin/` — archivi auto-generati.

---

### 3.6 — CONDIZIONI DI VENDITA `/condizioni/`
**Title**: "condizioni di vendita" · **H-tag**: nessun titolo H1 reale, testo legale corre dopo l'header.

#### TESTI
Pagina di **solo testo legale** (no media, no CTA, no micro-copy oltre al body). Contenuto: condizioni generali di vendita standard e-commerce, 19 articoli (Definizioni, Oggetto, Stipulazione, Registrazione, Prezzi, Pagamento, Spedizioni, Recesso, Foro di Ferrara…).
**Dato legale chiave**: "I beni… sono posti in vendita da **LUX di Saengwichien Patimai**, Via Carlo Mayr 65, 44121 Ferrara, codice fiscale **SNGPTM88T45Z241R**, partita IVA **02050050380**" → ditta individuale.
**Pagamenti dichiarati**: carte Visa/Mastercard (incl. PostePay), PayPal, Bonifico (IBAN IT29A0306913098100000010586). Spedizioni Italia 2-3 gg lavorativi.

#### STRUTTURA
1. Header · 2. Testo legale (19 articoli) · 3. Footer

---

### 3.7 — PRIVACY POLICY `/privacy/` → `/privacy-policy/`
**Nota**: `/privacy/` (linkata nel footer) **redirige** a `/privacy-policy/` (canonical). Stessa pagina.

#### TESTI
- **H2**: `Privacy` · sottotitolo "Informativa ai sensi dell'art. 13 del Codice della Privacy"
- **H4 sezioni**: `File di Registrazione (Log Files)` · `Questo sito web utilizza i Cookies` · `Cookie Policy` (inline — **nessuna pagina cookie separata**) · + sezioni successive su tipi di cookie / opt-out browser / minori.
- ⚠ Cita **D.Lgs. 196/2003** (Codice Privacy pre-GDPR). Nessun riferimento a GDPR (Reg. UE 2016/679).
- No media, no CTA.

#### STRUTTURA
1. Header · 2. Informativa privacy (log files, cookies, cookie policy inline) · 3. Footer

---

## 4. PROBLEMI / DEBITI RILEVATI (input per il rebuild)

1. **CTA rotte**: `prenotalo adesso` (BioZeroCinque, GiBlu) → puntano a `/` invece della pagina prenotazione. Dead-end commerciale.
2. **Social placeholder**: Facebook e Twitter nel footer → URL generici (`facebook.com/`, `twitter.com/`). Solo Instagram reale. (La pagina FB esiste — `facebook.com/luxginbar.distillery` nei meta — ma il footer non la linka.)
3. **Ancore relative**: `Chi siamo` usa `#chi_siamo` (senza `/`) → non funziona da pagine diverse dalla home.
4. **Igiene dati WooCommerce**: Saengwichien base in doppia categoria (luxgin + "Senza categoria" pubblica); Yuzu **senza SKU**; categoria "Senza categoria" indicizzabile.
5. **Privacy datata**: riferimento normativo pre-GDPR (D.Lgs 196/2003). Gap compliance da rifare.
6. **Naming incoerente**: "Lux Bar & Distillery" / "LUX Gin Bar & Distillery" / "LUX di Saengwichien Patimai". Inoltre **Chi Siamo cita Michele Pierri come fondatore**, ma il titolare legale è **Saengwichien Patimai** → discrepanza da chiarire col cliente.
7. **Peso media**: bottiglie = **GIF animate 806×1024** (pesanti); "video" = MP4 ricaricati da social; molte immagini scaricate da Instagram/FB (filename con ID numerici). Performance e qualità sorgente da rivedere.
8. **Semantica HTML rotta**: headline frammentate in widget Elementor separati ("deL␣L␣GIN", "Viaggia nel cuore / della / distillazione"), H-tag incoerenti (H3/H5 a caso), H1 = logo ripetuto. SEO on-page debole.
9. **Refusi**: caratteri orfani `c` nei blocchi gin in home.
10. **Architettura ibrida**: home one-pager (sezioni #servizi/#chi_siamo/#contatti) + shop WooCommerce separato. Da decidere se mantenere in rebuild.

---

## Appendice A — Pagine ausiliarie scoperte (oltre alla sitemap confermata)
`/mio-account/` · `/pagamento/` · `/categoria-prodotto/senza-categoria/` · `/tag-prodotto/gin/` · `/tag-prodotto/gin-tonic/` · `/tag-prodotto/london-dry-gin/`

## Appendice B — Cattura screenshot + dimensioni reali (da eseguire in locale)
Vedi file allegato `capture_lux.py`. Il sito è raggiungibile dal browser ma blocca i crawler gestiti: lo script va lanciato dal tuo ambiente Claude Code locale. Produce screenshot full-page di ogni pagina + `media_inventory.json` con `naturalWidth/Height`, dimensioni renderizzate e alt di ogni `<img>` — chiude il gap sulle `.png` decorative senza dimensione.
