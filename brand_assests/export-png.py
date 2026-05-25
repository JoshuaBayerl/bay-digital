from playwright.sync_api import sync_playwright
from pathlib import Path

base = Path(__file__).parent.resolve()

with sync_playwright() as p:
    browser = p.chromium.launch()

    # ── Brand Guidelines PNG ─────────────────────────────
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    page.goto(f'file:///{base / "brand-guidelines.html"}')
    page.wait_for_load_state("networkidle")
    page.screenshot(
        path=str(base / "brand-guidelines.png"),
        full_page=True
    )
    print("OK brand-guidelines.png")

    # ── Logo PNG (transparent background) ────────────────
    page2 = browser.new_page(viewport={"width": 600, "height": 200})
    page2.set_content("""<!DOCTYPE html>
<html><head><style>
  body { margin: 0; background: transparent;
         display: flex; align-items: center;
         justify-content: center; width: 600px; height: 200px; }
</style></head>
<body>
  <svg viewBox="0 0 280 84" width="420" height="126" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="#10B981"/>
        <stop offset="100%" stop-color="#047857"/>
      </linearGradient>
      <clipPath id="c"><rect x="0" y="2" width="80" height="80" rx="18"/></clipPath>
    </defs>
    <rect x="0" y="2" width="80" height="80" rx="18" fill="url(#g)"/>
    <path d="M0,55 C10,55 10,43 20,43 C30,43 30,55 40,55 C50,55 50,43 60,43 C70,43 70,55 80,55 L80,82 L0,82 Z"
          fill="#047857" fill-opacity="0.55" clip-path="url(#c)"/>
    <circle cx="17" cy="30" r="4.5" fill="white"/>
    <circle cx="40" cy="23" r="4.5" fill="white"/>
    <circle cx="63" cy="30" r="4.5" fill="white"/>
    <line x1="21.3" y1="28.8" x2="35.7" y2="24.2" stroke="white" stroke-width="1.8" stroke-opacity="0.5"/>
    <line x1="44.3" y1="24.2" x2="58.7" y2="28.8" stroke="white" stroke-width="1.8" stroke-opacity="0.5"/>
    <text x="98" y="46" font-family="'Segoe UI',system-ui,sans-serif"
          font-weight="800" font-size="36" fill="#0A0A0A" letter-spacing="-1.2">Bay</text>
    <text x="99" y="67" font-family="'Segoe UI',system-ui,sans-serif"
          font-weight="300" font-size="13.5" fill="#059669" letter-spacing="8">DIGITAL</text>
  </svg>
</body></html>""")
    page2.screenshot(
        path=str(base / "logo.png"),
        full_page=False,
        omit_background=True
    )
    print("OK logo.png")

    # ── Logo on dark background PNG ───────────────────────
    page3 = browser.new_page(viewport={"width": 600, "height": 200})
    page3.set_content("""<!DOCTYPE html>
<html><head><style>
  body { margin: 0; background: #0A0A0A;
         display: flex; align-items: center;
         justify-content: center; width: 600px; height: 200px; }
</style></head>
<body>
  <svg viewBox="0 0 280 84" width="420" height="126" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="#10B981"/>
        <stop offset="100%" stop-color="#047857"/>
      </linearGradient>
      <clipPath id="c"><rect x="0" y="2" width="80" height="80" rx="18"/></clipPath>
    </defs>
    <rect x="0" y="2" width="80" height="80" rx="18" fill="url(#g)"/>
    <path d="M0,55 C10,55 10,43 20,43 C30,43 30,55 40,55 C50,55 50,43 60,43 C70,43 70,55 80,55 L80,82 L0,82 Z"
          fill="#047857" fill-opacity="0.55" clip-path="url(#c)"/>
    <circle cx="17" cy="30" r="4.5" fill="white"/>
    <circle cx="40" cy="23" r="4.5" fill="white"/>
    <circle cx="63" cy="30" r="4.5" fill="white"/>
    <line x1="21.3" y1="28.8" x2="35.7" y2="24.2" stroke="white" stroke-width="1.8" stroke-opacity="0.5"/>
    <line x1="44.3" y1="24.2" x2="58.7" y2="28.8" stroke="white" stroke-width="1.8" stroke-opacity="0.5"/>
    <text x="98" y="46" font-family="'Segoe UI',system-ui,sans-serif"
          font-weight="800" font-size="36" fill="#FFFFFF" letter-spacing="-1.2">Bay</text>
    <text x="99" y="67" font-family="'Segoe UI',system-ui,sans-serif"
          font-weight="300" font-size="13.5" fill="#10B981" letter-spacing="8">DIGITAL</text>
  </svg>
</body></html>""")
    page3.screenshot(
        path=str(base / "logo-dark.png"),
        full_page=False
    )
    print("OK logo-dark.png")

    browser.close()

print("\nAlle PNGs exportiert nach:", base)
