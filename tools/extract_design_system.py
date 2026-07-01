#!/usr/bin/env python3
"""
LUX Distillery — estrattore DESIGN SYSTEM dai computed styles del DOM live.
Sistema Pappagallo / Step 3.

Perche' dal DOM e non dai file CSS: il sito gira su Elementor, dove palette,
tipografia e spacing stanno spalmati tra kit globale, stili inline e CSS
dinamico. Leggere getComputedStyle dal browser e' il metodo affidabile.
Da eseguire in locale (il sito blocca i crawler gestiti ma risponde al browser).

  pip install playwright
  playwright install chromium
  python extract_design_system.py    ->  design_system.json

L'output mappa 1:1 lo schema: palette / typography / spacing / components / animations.
"""
import asyncio
import json
import pathlib
from collections import Counter
from playwright.async_api import async_playwright

HOME = "https://www.luxdistillery.it/"
PAGES = {
    "home":     HOME,
    "negozio":  "https://www.luxdistillery.it/negozio/",
    "prodotto": "https://www.luxdistillery.it/prodotto/gin-2/",
    "crea-gin": "https://www.luxdistillery.it/crea-il-tuo-london-dry-gin/",
}

# ---------- snippet JS (computed styles dal DOM) ----------

JS_PALETTE = """
() => {
  const tally = {};
  const add = (c) => { if(!c) return; if(c==='rgba(0, 0, 0, 0)'||c==='transparent') return; tally[c]=(tally[c]||0)+1; };
  document.querySelectorAll('*').forEach(el => { const s=getComputedStyle(el); add(s.color); add(s.backgroundColor); add(s.borderTopColor); });
  const top = Object.entries(tally).sort((a,b)=>b[1]-a[1]).slice(0,24);
  const pick = (sel) => { const el=document.querySelector(sel); if(!el) return null; const s=getComputedStyle(el); return {color:s.color,bg:s.backgroundColor,border:s.borderTopColor}; };
  return {
    most_common: top,
    body:   pick('body'),
    h1:     pick('h1'),
    h2:     pick('h2'),
    link:   pick('a'),
    button: pick('.elementor-button, .single_add_to_cart_button, button, .button'),
    header: pick('header, .elementor-location-header, #masthead, .site-header'),
  };
}
"""

JS_TYPOGRAPHY = """
() => {
  const f = (sel) => { const el=document.querySelector(sel); if(!el) return null; const s=getComputedStyle(el); return {family:s.fontFamily,size:s.fontSize,weight:s.fontWeight,lineHeight:s.lineHeight,letterSpacing:s.letterSpacing,transform:s.textTransform}; };
  const sizes=new Set(), weights=new Set(), families=new Set();
  document.querySelectorAll('h1,h2,h3,h4,h5,h6,p,a,span,li,button,input,label').forEach(el=>{ const s=getComputedStyle(el); sizes.add(s.fontSize); weights.add(s.fontWeight); families.add(s.fontFamily); });
  return {
    body:   f('body'),
    h1:f('h1'), h2:f('h2'), h3:f('h3'), h4:f('h4'),
    button: f('.elementor-button, button, .single_add_to_cart_button'),
    nav:    f('.elementor-nav-menu a, nav a'),
    distinct_sizes:[...sizes], distinct_weights:[...weights], distinct_families:[...families],
    google_fonts: [...document.querySelectorAll('link[href*="fonts.googleapis"],link[href*="fonts.gstatic"]')].map(l=>l.href),
  };
}
"""

JS_SPACING = """
() => {
  const m = (sel) => { const el=document.querySelector(sel); if(!el) return null; const s=getComputedStyle(el); return {padding:s.padding,margin:s.margin,maxWidth:s.maxWidth,width:s.width}; };
  const widths=[...document.querySelectorAll('.elementor-container,.e-con-inner,main,.site-content,.elementor-widget-wrap')].map(el=>getComputedStyle(el).maxWidth).filter(w=>w&&w!=='none');
  // breakpoint da @media (solo fogli same-origin; cross-origin -> catch)
  const bps=new Set();
  for(const sheet of document.styleSheets){ let rules; try{rules=sheet.cssRules;}catch(e){continue;} if(!rules) continue;
    for(const r of rules){ if(r.media&&r.media.mediaText) bps.add(r.media.mediaText); if(r.conditionText) bps.add(r.conditionText); } }
  return {
    section:   m('.elementor-section, .e-con, section'),
    container: m('.elementor-container, .e-con-inner'),
    content_max_width_candidates: [...new Set(widths)],
    media_breakpoints: [...bps].filter(b=>/px/.test(b)).slice(0,40),
  };
}
"""

JS_COMPONENTS = """
() => {
  const g = (sel) => { const el=document.querySelector(sel); if(!el) return null; const s=getComputedStyle(el); return {borderRadius:s.borderRadius,bg:s.backgroundColor,color:s.color,border:s.border,boxShadow:s.boxShadow,padding:s.padding,textTransform:s.textTransform,letterSpacing:s.letterSpacing}; };
  // hover dei bottoni dal CSSOM
  const hovers=[];
  for(const sheet of document.styleSheets){ let rules; try{rules=sheet.cssRules;}catch(e){continue;} if(!rules) continue;
    for(const r of rules){ if(r.selectorText && r.selectorText.includes(':hover') && /button|btn|add[-_]to[-_]cart|elementor-button/i.test(r.selectorText)) hovers.push({sel:r.selectorText, css:r.style.cssText}); } }
  return {
    button: g('.elementor-button, .single_add_to_cart_button, .button, button'),
    card:   g('li.product, .product, .elementor-widget-woocommerce-products .product'),
    input:  g('input[type=text], input[type=email], .input-text'),
    select: g('select'),
    button_hover_rules: hovers.slice(0,12),
  };
}
"""

JS_NAV_STATE = """
() => {
  const h = document.querySelector('header, .elementor-location-header, #masthead, .site-header');
  if(!h) return null;
  const s = getComputedStyle(h);
  return {position:s.position, background:s.backgroundColor, height:s.height, transform:s.transform, opacity:s.opacity, top:s.top, boxShadow:s.boxShadow};
}
"""

JS_ANIMATIONS = """
() => {
  const trans=[];
  document.querySelectorAll('*').forEach(el=>{ const t=getComputedStyle(el).transition; if(t && t!=='all 0s ease 0s' && t!=='none 0s ease 0s') trans.push(t); });
  const imgs=[...document.querySelectorAll('img')];
  return {
    sample_transitions: [...new Set(trans)].slice(0,30),
    lazy_images: document.querySelectorAll('img[loading="lazy"]').length,
    total_images: imgs.length,
    animated_gifs: imgs.filter(i=>/\\.gif/i.test(i.currentSrc||i.src)).length,
    videos: document.querySelectorAll('video').length,
    elementor_motion: document.querySelectorAll('.elementor-motion-effects-element,[data-motion-fx],.elementor-sticky').length,
    aos: document.querySelectorAll('[data-aos]').length,
    settings_with_fx: [...document.querySelectorAll('[data-settings]')].map(e=>e.getAttribute('data-settings')).filter(d=>/animation|motion|_fx|sticky|parallax/i.test(d)).slice(0,15),
  };
}
"""


def rgb_to_hex(rgb: str):
    if not rgb or not rgb.startswith("rgb"):
        return rgb
    nums = rgb[rgb.find("(") + 1:rgb.find(")")].split(",")
    try:
        r, g, b = (int(float(n)) for n in nums[:3])
        return f"#{r:02X}{g:02X}{b:02X}"
    except Exception:
        return rgb


def hexify(obj):
    if isinstance(obj, str):
        return rgb_to_hex(obj) if obj.startswith("rgb") else obj
    if isinstance(obj, list):
        return [hexify(x) for x in obj]
    if isinstance(obj, dict):
        return {k: hexify(v) for k, v in obj.items()}
    return obj


async def battery(page):
    return {
        "palette":     hexify(await page.evaluate(JS_PALETTE)),
        "typography":  await page.evaluate(JS_TYPOGRAPHY),
        "spacing":     await page.evaluate(JS_SPACING),
        "components":  hexify(await page.evaluate(JS_COMPONENTS)),
        "animations":  await page.evaluate(JS_ANIMATIONS),
    }


async def nav_scroll_test(page):
    at_top = await page.evaluate(JS_NAV_STATE)
    await page.evaluate("window.scrollTo(0, 700)")
    await page.wait_for_timeout(700)
    scrolled = await page.evaluate(JS_NAV_STATE)
    at_top = hexify(at_top); scrolled = hexify(scrolled)
    verdict = {"at_top": at_top, "scrolled": scrolled}
    if at_top and scrolled:
        verdict["sticky"] = scrolled["position"] in ("fixed", "sticky")
        verdict["transparent_at_top"] = at_top["background"] in ("transparent", "#000000") or "rgba" in str(at_top["background"]) and at_top["background"].endswith("0)")
        verdict["color_change_on_scroll"] = at_top["background"] != scrolled["background"]
    return verdict


async def main():
    out = {"_source": HOME, "per_page": {}, "navbar_scroll": None}
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1440, "height": 900})
        for name, url in PAGES.items():
            try:
                await page.goto(url, wait_until="networkidle", timeout=60000)
            except Exception as e:
                print(f"x {name}: {e}"); continue
            for label in ("Accept All", "Accept"):
                try:
                    await page.click(f"text={label}", timeout=1500); break
                except Exception:
                    pass
            await page.wait_for_timeout(600)
            out["per_page"][name] = await battery(page)
            if name == "home":
                out["navbar_scroll"] = await nav_scroll_test(page)
            print(f"v {name}")
        await browser.close()

    # sintesi rapida palette (top colori della home, gia' in hex)
    home_pal = out["per_page"].get("home", {}).get("palette", {})
    out["palette_summary_home"] = home_pal.get("most_common", [])

    pathlib.Path("design_system.json").write_text(
        json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print("\nFatto -> design_system.json  (riempi con questo il dizionario DESIGN_SYSTEM)")


if __name__ == "__main__":
    asyncio.run(main())
