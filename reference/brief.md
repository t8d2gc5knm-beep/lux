# Brief tecnico v2 — Rebuild LUX Gin Bar & Distillery
**Sistema Pappagallo · Step 4 (rev.)** — direzione visiva **Midnight Editorial · nero + verdi botanici**
Riferimenti: `index.html` (landing prototipo = fonte di verità visiva) · `lux-distillery-content-map.md` (testi/media/struttura)
Modello: **redesign** · E-commerce: **Snipcart** · Booking: **WhatsApp + Cal.com**

> **Risolto in questo giro:** direzione = Midnight Editorial · accento = **verdi botanici** (non arancio/blu del prompt) · font = **Clash Display + Inter**.
> **Ancora da confermare:** (a) CMS editabile dal cliente (Content Collections vs Storyblok) · (b) fondatore nel Chi Siamo (Michele Pierri vs titolare legale Saengwichien Patimai) · (c) re-export immagini (oggi sono GIF da social).

---

## 0. Direzione visiva — Midnight Editorial (adattata)

Brutalist-editoriale + lusso fashion: bianco puro su nero, tipografia display enorme, bordi a filo, blend modes, light leaks. **Scostamento dal prompt sorgente:** niente arancio/blu — accento **verde botanico**, perché derivato dal soggetto (le bottiglie sono nere → `BOTT-NERO`; il verde sono le botaniche che *sono* l'identità del gin: salvia, lemongrass, alga kombu). Tre verdi: emerald (accento), lime/lemongrass + teal/juniper (i due light leak caldo/freddo che sostituiscono orange/blue).
**Firma del progetto:** il motivo dei **batch numerati `N°__/050`** (dettaglio vero: max 50 bottiglie numerate) usato come marcatore editoriale ricorrente (hero, product card).
**Mandato:** mantenere contrasto bianco-su-nero, foto alto contrasto (grayscale a riposo → colore su hover), **niente radius > 4px**.

---

## 1. Obiettivo
Ricostruire il sito di **LUX Gin Bar & Distillery** (microdistilleria + gin bar, Ferrara). Tre funzioni: **prenotazione esperienza "crea il tuo gin"** (€200, conversione primaria) · **vendita 5 gin in bottiglia** (€45–50) · **storytelling + lead B2B conto terzi**. Si ricostruisce per conversione, performance, SEO locale Ferrara e fiducia (l'attuale ha CTA rotte, HTML rotto, GIF pesanti, privacy pre-GDPR). Target: **B2C** appassionati/regalo esperienziale/turisti a Ferrara + **B2B** HORECA. Tono: dark, elegante, artigianale.

## 2. Stack
- **Astro 5** + **Tailwind 4** + **TypeScript** · **GSAP** (ScrollTrigger) + **Lenis** (smooth scroll).
- **Font self-hosted** via `@fontsource`/woff2: **Clash Display** (display, da Fontshare → self-host) + **Inter** (body). *Nel prototipo sono via CDN; in produzione self-host (GDPR + perf).*
- **E-commerce (5 SKU): Snipcart** (Stripe dietro, age-gate). Alt lean: Stripe Payment Links. Solo se serve backend WP: WooCommerce headless.
- **Booking esperienza:** WhatsApp deep-link (`wa.me/393921996331`, CTA primaria) + **Cal.com** embed (slot 18:30–20:30 / 21:00–23:00). Form → email fallback.
- Hosting **Netlify/Vercel** · Analytics **Plausible/Umami** · Consent **Iubenda** · Contenuti gin **Astro Content Collections** (MD) o Storyblok se editabile.

## 3. Struttura file
```
src/
├── layouts/BaseLayout.astro        # head, SEO/JSON-LD, font self-host, init Lenis+GSAP, AgeGate, grain overlay
├── pages/
│   ├── index.astro                 # landing (vedi index.html prototipo)
│   ├── esperienza.astro            # narrativa + Cal.com + WhatsApp
│   ├── gin/{index,[slug]}.astro     # catalogo + scheda (da content collection)
│   ├── chi-siamo.astro · contatti.astro · condizioni.astro · privacy.astro · 404.astro
├── components/
│   ├── layout/  MixBlendNav · Footer(ghost) · MobileMenu · CookieBanner · WhatsAppFab · AgeGate · LightLeaks · Grain
│   ├── ui/      Button(green|ghost) · Label · Section · Container · ExploreLink · EditionTag · Reveal
│   ├── home/    Hero · StatsGrid · EditorialRow · GalleryBand(parallax) · LavorazioniStrip · ExperienceCta
│   ├── shop/    ProductCard · ProductGrid · ProductGallery · SnipcartButton
│   └── booking/ BookingEmbed · BookingForm · WhatsAppCta
├── content/gin/*.md  (5 prodotti: nome, slug, prezzo, sku, stock, gradazione, botaniche[], immagine, descrizione)
├── styles/{tokens.css, global.css}
├── lib/{seo.ts, motion.ts}
└── data/site.ts                    # NAP, social, nav, orari (single source)
```

## 4. Design tokens (definitivi — come nel prototipo)
```css
:root{
  /* COLORI — nero + verdi botanici */
  --bg:#050505; --bg-2:#0a0a0a;            /* base / footer */
  --fg:#ffffff; --muted:rgba(255,255,255,.42); --faint:rgba(255,255,255,.62);
  --line:rgba(255,255,255,.07); --line-2:rgba(255,255,255,.14);
  --green:#34d399;            /* emerald — accento (link, numeri, hover, CTA) */
  --green-bright:#6ee7b7;     /* hover/highlight */
  --green-deep:#064e3b;       /* overlay/profondità card */
  --glow-lime:#84cc16;        /* light leak caldo (lemongrass/absinthe) */
  --glow-teal:#0d9488;        /* light leak freddo (juniper) */

  /* TIPOGRAFIA */
  --font-display:"Clash Display",sans-serif;  /* 500/600/700, letter-spacing -.04em, line-height .95 */
  --font-body:"Inter",sans-serif;             /* 300/400/500/700, body line-height 1.6 */
  --fs-hero:clamp(64px,15vw,260px);
  --fs-h2:clamp(34px,6vw,76px);
  --fs-h3:clamp(24px,3.4vw,46px);
  --fs-body:clamp(17px,1.5vw,21px);
  --label:10px / 700 / uppercase / tracking .2em;   /* labels & metadata */

  /* SPACING / LAYOUT */
  --maxw:1440px; --gutter:clamp(20px,5vw,72px); --section-y:clamp(70px,11vw,150px);
  /* scala 4px: 4 8 12 16 24 32 48 64 96 128 */

  --radius:2px;               /* MAI > 4px */
  --ease:cubic-bezier(.22,1,.36,1);
  --dur:1s (reveal) · .35s (hover) · 1.6–2s (image scale);
}
```
**Breakpoint** (Tailwind default): sm640 · md768 · lg1024 · xl1280 · 2xl1536.

## 5. Pagine + componenti

**Landing `/`** (ordine dal prototipo): `MixBlendNav` → `Hero` (tipografia enorme "Distilla il tuo gin" sovrapposta a immagine 4:5 + light leaks + batch `N°__/050` + floating desc) → `StatsGrid` (4 celle staggered: 2018 · 50 numerate · 15+ · €200) → `EditorialRow ×3` (01 L'esperienza / 02 Il metodo / 03 Le botaniche — index sticky con numero verde, Explore link con freccia) → `GalleryBand` (parallax, caption) → `ProductGrid` (5 `ProductCard`) → `LavorazioniStrip` (6 shot, caption-on-hover) → `ExperienceCta` (prezzi + WhatsApp/email) → `Footer` (ghost "LUX", mail enorme, NAP, social).

**Esperienza** `Hero` + narrativa + pricing card (€200/4pax · +€25/persona · +€50 bottiglia) + `BookingEmbed` (Cal.com) + `WhatsAppCta` + FAQ.
**Catalogo `/gin`** `ProductGrid` (5 card) + `SnipcartButton`.
**Scheda `/gin/[slug]`** `ProductGallery` + info (prezzo/gradazione/botaniche/stock/`N°/050`) + `SnipcartButton` + descrizione + correlati + JSON-LD Product.
**Chi siamo** storia + metodo (alambicco bagnomaria, batch 50) — *chiarire fondatore*.
**Contatti** NAP + mappa + form + WhatsApp + lead B2B. **Legali** condizioni (ripulite) + privacy (**rifare GDPR**) + 404.

### Spec componenti chiave
- **MixBlendNav** — `position:fixed; z-50; mix-blend-mode:difference`; testo bianco (inverte su immagini chiare); pill "Prenota" border→**hover verde** su testo scuro. Mobile: menu a parte.
- **LightLeaks** — div assoluti `border-radius:9999px; filter:blur(120px); mix-blend:screen`, opacità 10–16%; lime+teal in angoli opposti di hero/band/cta/footer.
- **ProductCard** — media 3:4, immagine `grayscale(.85)` + overlay `--green-deep` (mix-blend:color) → su hover `grayscale(0)` + `scale(1.05)` + overlay via; tag `N°__/050`; foot con prezzo (Clash) + "Aggiungi" verde (= Snipcart trigger).
- **EditorialRow** — grid 3/9 col; index sticky `top:120px` con outline-stroke + numero verde; narrativa max ~62ch.
- **GalleryBand / Strip** — band 21:9 con parallax leggero; strip grayscale→colore + caption-on-hover.
- **Footer** — bg `--bg-2`, mail/CTA enorme (Clash) con underline che si ispessisce+verde su hover; ghost brand "LUX" 30vw opacità .05 tagliato in basso.

## 6. Contenuti — dove usare cosa
Testi completi in `lux-distillery-content-map.md` §3. Copy della landing **già scritto** nel prototipo (hero, editorial, stats, cta, footer) — riusabile 1:1. Mappa: hero "Distilla il tuo gin" + desc botaniche/bottiglia-col-nome · stats reali (2018/50/15+/€200) · editorial da §3.1+§3.2 (esperienza, metodo, botaniche) · 5 schede da §3.4 (con SKU/stock/prezzo — **assegnare SKU Yuzu**) · lavorazioni = gallery 15 alt-SEO §3.1 · NAP/legale da §2.2.
**Immagini:** URL estratti = sorgente, ma **re-export obbligatorio** — bottiglie sono GIF 806×1024 → WebP/AVIF o `<video>`; foto da IG/FB qualità scarsa → chiedere originali HD al cliente; alt-SEO gallery già pronti. **Da chiedere al cliente:** logo SVG, foto prodotto pro, foto ambiente HD, link FB reale.

## 7. Miglioramenti
**UX** — correggere CTA rotte (i "prenotalo adesso" andavano in home); gerarchia: Prenota (primaria) + Acquista (secondaria); ancore assolute `/#…`; **age gate** alcolici; WhatsApp canale primario; rimuovere social placeholder; pricing esperienza chiaro; FAQ.
**SEO** — un H1 semantico/pagina (ora è il logo); gerarchia H2/H3; meta per pagina; JSON-LD `Distillery`/`LocalBusiness`+`Product`+`Event`+`Breadcrumb`; sitemap+robots; locale Ferrara ("gin Ferrara", "crea il tuo gin Ferrara"); alt su tutte le immagini; OG/Twitter con immagini reali (non il logo).
**Performance** — **eliminare GIF pesanti** → WebP/AVIF/`<video>`; `astro:assets` responsive + lazy + LQIP; **font self-hosted**; Astro zero-JS (isole solo Snipcart/booking/menu/animazioni); rimuovere bloat plugin WP; target Lighthouse 90+/CWV verdi.
**Accessibilità** — contrasto AA su dark (verde su nero ok; **verificare verde su immagini chiare nella mix-blend nav**); focus visibili; tastiera; ARIA su menu/drawer/accordion; **`prefers-reduced-motion`** disattiva Lenis/GSAP/parallax/scale (già nel prototipo); cookie banner accessibile; alt su immagini grayscale.
**Compliance/dati** — privacy GDPR (Reg. UE 2016/679); consent reale con blocco preventivo; age verification; dati fiscali ditta individuale in checkout/fattura; igiene WooCommerce (SKU Yuzu, rimuovere "Senza categoria", naming brand unico).

---
### Prossimo step (5)
Conferma CMS + fondatore → genero il prompt operativo Claude Code per montare progetto Astro, token, `BaseLayout`, `MixBlendNav`, `Hero` e `ProductCard` partendo dal prototipo `index.html`.
