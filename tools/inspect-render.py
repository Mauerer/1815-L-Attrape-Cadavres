"""Inspeciona HTML autossuficiente no Chromium sem iniciar servidor HTTP.
Requisitos: pip install playwright; Chromium instalado.
Uso: python tools/inspect-render.py site/estavel/index.html
"""
import hashlib
import os
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

source = Path(sys.argv[1]).read_text(encoding="utf-8")
out = Path("render-inspection")
out.mkdir(exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path=os.getenv("CHROMIUM_PATH", "/usr/bin/chromium"),
        headless=True, args=["--no-sandbox", "--disable-gpu"])
    try:
        page = browser.new_page(viewport={"width": 560, "height": 1000})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.set_content(source, wait_until="domcontentloaded", timeout=12000)
        page.locator("#tabInspect").click()
        canvas = page.locator("canvas").first
        hashes = set()
        for view in ("front", "side", "back", "quarter"):
            page.locator(f'#views button[data-v="{view}"]').click()
            assert canvas.evaluate("(c)=>getComputedStyle(c).visibility") == "visible"
            data = canvas.evaluate("(c)=>c.toDataURL()")
            hashes.add(hashlib.sha256(data.encode()).hexdigest())
            page.locator("#stage").screenshot(path=str(out / f"{view}.png"))
        assert len(hashes) == 4, "Os quatro ângulos não produziram imagens distintas."
        assert not errors, errors
        print("Renderização funcional. Inspecione visualmente as quatro capturas.")
    finally:
        browser.close()
