#!/usr/bin/env python3
"""
LUX Distillery — cattura screenshot full-page + inventario media reale.
Sistema Pappagallo / Step 2 (media capture in locale).

Perche' in locale: il sito risponde ai browser ma blocca i crawler gestiti.
Lanciandolo dalla tua macchina (dove Claude Code gira) ottieni:
  - screenshot full-page di ogni pagina (resa visiva reale: colori/font/layout)
  - media_inventory.json: per ogni <img> -> src, alt, naturalWidth/Height,
    dimensioni renderizzate. Chiude il gap sulle .png decorative senza dimensione.

Setup:
  pip install playwright
  playwright install chromium
  python capture_lux.py
"""
import asyncio
import json
import pathlib
from playwright.async_api import async_playwright

OUT = pathlib.Path("lux_capture")
OUT.mkdir(exist_ok=True)

URLS = {
    "home":         "https://www.luxdistillery.it/",
    "crea-gin":     "https://www.luxdistillery.it/crea-il-tuo-london-dry-gin/",
    "negozio":      "https://www.luxdistillery.it/negozio/",
    "p-ferrara":    "https://www.luxdistillery.it/prodotto/gin-2/",
    "p-saeng":      "https://www.luxdistillery.it/prodotto/saengwichien-gin/",
    "p-pineapple":  "https://www.luxdistillery.it/prodotto/gin/",
    "p-ecuador":    "https://www.luxdistillery.it/prodotto/gin-fruttato/",
    "p-yuzu":       "https://www.luxdistillery.it/prodotto/saengwichien-yuzu-london-dry-gin-70cl/",
    "carrello":     "https://www.luxdistillery.it/carrello/",
    "condizioni":   "https://www.luxdistillery.it/condizioni/",
    "privacy":      "https://www.luxdistillery.it/privacy-policy/",
}

EXTRACT_IMGS = """
els => els.map(e => ({
    src: e.currentSrc || e.src,
    alt: e.alt || null,
    naturalW: e.naturalWidth,
    naturalH: e.naturalHeight,
    shownW: Math.round(e.getBoundingClientRect().width),
    shownH: Math.round(e.getBoundingClientRect().height)
})).filter(i => i.src)
"""


async def main():
    inventory = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1440, "height": 900})
        for name, url in URLS.items():
            try:
                await page.goto(url, wait_until="networkidle", timeout=60000)
            except Exception as e:
                print(f"x {name}: {e}")
                continue
            # chiudi il banner cookie se presente (per screenshot puliti)
            for label in ("Accept All", "Accept"):
                try:
                    await page.click(f"text={label}", timeout=1500)
                    break
                except Exception:
                    pass
            await page.wait_for_timeout(800)  # lascia caricare le gif/lazy img
            await page.screenshot(path=str(OUT / f"{name}.png"), full_page=True)
            imgs = await page.eval_on_selector_all("img", EXTRACT_IMGS)
            inventory[name] = {"url": url, "img_count": len(imgs), "images": imgs}
            print(f"v {name}: {len(imgs)} img -> {name}.png")
        await browser.close()

    (OUT / "media_inventory.json").write_text(
        json.dumps(inventory, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"\nFatto. Screenshot + media_inventory.json in ./{OUT}/")


if __name__ == "__main__":
    asyncio.run(main())
