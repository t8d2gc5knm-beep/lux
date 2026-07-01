# Kickoff — Sito LUX Gin Bar & Distillery

Ricostruiamo da zero il sito di **LUX Gin Bar & Distillery** (microdistilleria + gin bar, Ferrara).

**File di riferimento (in `reference/`):**
- `reference/prototype.html` → prototipo della landing = **VERITÀ VISIVA**. Replica questo.
- `reference/brief.md` → brief tecnico completo (stack, struttura, token, componenti, miglioramenti).
- `reference/content-map.md` → testi e URL immagini reali estratti dal sito vecchio.

Segui prototipo e brief **alla lettera**. Non reinventare lo stile. (`tools/` contiene due script Python opzionali per catturare screenshot e i computed-styles del sito vecchio — non servono per partire.)

## Stack
Astro 5 + Tailwind 4 + TypeScript + GSAP (ScrollTrigger) + Lenis.
Font self-hosted via @fontsource: Clash Display (display) + Inter (body). Deploy: Netlify.
Prodotti via Astro Content Collections (5 file MD). Niente WordPress.

## Milestone 1 — fermati qui per review
1. Init progetto Astro + Tailwind 4 + TS + integrazioni; cartelle come brief §3.
2. `src/styles/tokens.css` con le custom properties qui sotto + mapping in `tailwind.config`.
3. `BaseLayout.astro`: head + SEO base + font self-host + init Lenis/GSAP + grain overlay + guard `prefers-reduced-motion`.
4. Componenti: `MixBlendNav`, `Hero`, `ProductCard` (+ ui: `Button`, `Label`, `ExploreLink`, `EditionTag`, `Reveal`, `LightLeaks`).
5. `index.astro`: monta la home replicando l'ordine del prototipo (nav → hero → stats → 3 editorial → band → catalogo 5 gin → strip → cta → footer). Copy reale dal prototipo; 5 prodotti dalla content collection.

**NON ancora:** pagine esperienza/scheda/legali, Snipcart, Cal.com. Immagini: placeholder locali o gli URL del prototipo come temporanei (gli originali sono GIF da re-esportare).

## Token (dal prototipo)
```
--bg:#050505 · --bg-2:#0a0a0a · --fg:#fff · --muted:rgba(255,255,255,.42) · --faint:rgba(255,255,255,.62)
--line:rgba(255,255,255,.07) · --line-2:rgba(255,255,255,.14)
--green:#34d399 · --green-bright:#6ee7b7 · --green-deep:#064e3b · --glow-lime:#84cc16 · --glow-teal:#0d9488
display "Clash Display" (500/600/700, -.04em, line-height .95) · body "Inter" (300/400/500/700, line-height 1.6)
fs: hero clamp(64px,15vw,260px) · h2 clamp(34px,6vw,76px) · body clamp(17px,1.5vw,21px) · label 10px/700/upper/.2em
--radius:2px (MAI >4px) · --maxw:1440px · --gutter:clamp(20px,5vw,72px) · --section-y:clamp(70px,11vw,150px)
--ease:cubic-bezier(.22,1,.36,1) · breakpoint: Tailwind default (sm640 md768 lg1024 xl1280)
```

## Non-negoziabili
- Responsive fino a mobile; focus tastiera visibile; `prefers-reduced-motion` disattiva Lenis/GSAP/parallax/scale.
- Base bianco-su-nero, verde = solo accento (no verde acido). Radius mai >4px.
- Un H1 semantico per pagina. Zero JS dove non serve (isole solo per nav mobile + animazioni). Niente localStorage.

## Output atteso
Progetto che builda con `npm run dev`, home fedele al prototipo. Poi fermati e dimmi cosa manca o non torna.

## Da decidere (non bloccano la Milestone 1)
- **CMS**: parto da Content Collections in MD (bastano per 5 prodotti). Se il cliente deve editare da solo → Storyblok dopo.
- **Fondatore** del "Chi Siamo" (Michele Pierri vs titolare Saengwichien Patimai): serve solo per quella pagina, da chiarire col cliente.
