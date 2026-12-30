#!/usr/bin/env python3
"""Headless browser QA script for single-file interactive HTML study guides.

Checks:
  1. Zero console errors and zero uncaught page errors.
  2. Zero document-level horizontal overflow on desktop (1280x900) and mobile (390x844).
  3. Clicks through all button-group controls inside <article> elements.
  4. Saves optional section screenshots for visual inspection.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright


def main() -> int:
    parser = argparse.ArgumentParser(description="Interactive Playwright QA for study-guide HTML.")
    parser.add_argument("html_path", type=Path, help="Path to the HTML file.")
    parser.add_argument("--out-dir", type=Path, default=Path("./qa_out"), help="Screenshot output directory.")
    parser.add_argument("--channel", default="chrome", help="Playwright browser channel (empty string uses bundled Chromium).")
    parser.add_argument("--screenshot-ids", nargs="*", default=[], help="Optional article IDs to screenshot.")
    parser.add_argument("--dark-check", action="store_true", help="Click #btn-theme-toggle if present and capture dark_top.png.")
    args = parser.parse_args()

    html_path = args.html_path.resolve()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    errors: list[str] = []
    launch_kwargs = {"headless": True}
    if args.channel:
        launch_kwargs["channel"] = args.channel

    with sync_playwright() as p:
        browser = p.chromium.launch(**launch_kwargs)
        page = browser.new_page(viewport={"width": 1280, "height": 900})
        page.on("pageerror", lambda e: errors.append(f"PAGEERROR: {e}"))
        page.on("console", lambda m: errors.append(f"CONSOLE: {m.text}") if m.type == "error" else None)

        page.goto(html_path.as_uri(), wait_until="load")
        page.wait_for_timeout(200)

        overflow_desktop = page.evaluate("document.documentElement.scrollWidth > window.innerWidth")
        page.set_viewport_size({"width": 390, "height": 844})
        page.wait_for_timeout(120)
        overflow_mobile = page.evaluate("document.documentElement.scrollWidth > window.innerWidth")
        page.set_viewport_size({"width": 1280, "height": 900})

        btns = page.locator("article .btn-row button.ctrl-btn")
        clicked = 0
        for i in range(btns.count()):
            b = btns.nth(i)
            if b.is_visible() and b.is_enabled():
                b.click()
                clicked += 1

        page.add_style_tag(content="#site-top-nav { position: static !important; }")
        for aid in args.screenshot_ids:
            loc = page.locator(f"#{aid}")
            if loc.count():
                loc.screenshot(path=str(args.out_dir / f"{aid}.png"))

        if args.dark_check and page.locator("#btn-theme-toggle").count():
            page.locator("#btn-theme-toggle").click()
            page.wait_for_timeout(100)
            page.screenshot(path=str(args.out_dir / "dark_top.png"))

        browser.close()

    print(f"Clicked buttons: {clicked}")
    print(f"Desktop overflow: {overflow_desktop} | Mobile overflow: {overflow_mobile}")
    print(f"Errors: {errors}")

    return 1 if (errors or overflow_desktop or overflow_mobile) else 0


if __name__ == "__main__":
    raise SystemExit(main())
