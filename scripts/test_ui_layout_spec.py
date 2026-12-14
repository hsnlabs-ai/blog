#!/usr/bin/env python3
"""UI layout invariants for Founder Callout & CTA across viewports, rotations, and drag gestures."""

import functools
import http.server
import socketserver
import threading
from pathlib import Path
from playwright.sync_api import sync_playwright

SITE_DIR = Path("/Users/hugosoares/blog_hsn_labs/site")

VIEWPORTS = [
    1600, 1440, 1366, 1280, 1200, 1140, 1100, 1024, 992, 960,
    921, 920, 840, 768, 640, 540, 480, 414, 375, 360,
]

LABELS_PT = [
    "Tem um projeto em mente?",
    "Vamos falar sobre o seu projeto?",
    "Pensando em construir algo novo?",
    "Quer trocar uma ideia sobre seu projeto?",
    "Precisa de ajuda para começar?",
]

LABELS_EN = [
    "Have a project in mind?",
    "Let's talk about your project",
    "Building something new?",
    "Want to run an idea by me?",
    "Need help getting started?",
]


class BlogSubpathHandler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        clean = path.split("?")[0].split("#")[0]
        if clean == "/blog" or clean == "/blog/":
            clean = "/"
        elif clean.startswith("/blog/"):
            clean = clean[5:]
        return super().translate_path(clean)

    def log_message(self, format, *args):
        pass


def check_page(page, url, labels):
    page.goto(url, wait_until="load")
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(150)

    for w in VIEWPORTS:
        page.set_viewport_size({"width": w, "height": 900})
        page.wait_for_timeout(40)
        for lbl in labels:
            res = page.evaluate(
                """(lbl) => {
                    const card = document.querySelector('.founder-callout-card');
                    const idBox = card.querySelector('.founder-callout-identity');
                    const labelEl = card.querySelector('.founder-callout-label');
                    const creds = card.querySelector('.founder-cred-group');
                    const btn = card.querySelector('.founder-callout-btn');
                    labelEl.textContent = lbl;

                    const cr = card.getBoundingClientRect();
                    const ir = idBox.getBoundingClientRect();
                    const gr = creds.getBoundingClientRect();
                    const br = btn.getBoundingClientRect();

                    const overlap = (a, b) => !(a.right <= b.left + 1 || a.left >= b.right - 1 || a.bottom <= b.top + 1 || a.top >= b.bottom - 1);

                    return {
                        scrollW: card.scrollWidth,
                        clientW: card.clientWidth,
                        docScrollW: document.documentElement.scrollWidth,
                        docClientW: document.documentElement.clientWidth,
                        btnInsideCard: br.left >= cr.left + 4 && br.right <= cr.right - 4 && br.top >= cr.top + 4 && br.bottom <= cr.bottom - 4,
                        credsInsideCard: gr.left >= cr.left + 4 && gr.right <= cr.right - 4,
                        idInsideCard: ir.left >= cr.left + 4 && ir.right <= cr.right - 4,
                        btnOverlapsCreds: overlap(br, gr),
                        btnOverlapsId: overlap(br, ir),
                        btnHeight: Math.round(br.height),
                        btnWidth: Math.round(br.width),
                    };
                }""",
                lbl,
            )
            assert res["scrollW"] <= res["clientW"], f"Card horizontal overflow on {url} @ {w}px ({lbl}): {res}"
            assert res["docScrollW"] <= res["docClientW"], f"Document horizontal overflow on {url} @ {w}px ({lbl}): {res}"
            assert res["btnInsideCard"], f"CTA button clipped/outside card on {url} @ {w}px ({lbl}): {res}"
            assert res["credsInsideCard"], f"Partner logos clipped/outside card on {url} @ {w}px ({lbl}): {res}"
            assert res["idInsideCard"], f"Identity block clipped/outside card on {url} @ {w}px ({lbl}): {res}"
            assert not res["btnOverlapsCreds"], f"CTA button overlaps partner logos on {url} @ {w}px ({lbl}): {res}"
            assert not res["btnOverlapsId"], f"CTA button overlaps identity block on {url} @ {w}px ({lbl}): {res}"
            assert res["btnHeight"] >= 32 and res["btnWidth"] >= 110, f"CTA button collapsed on {url} @ {w}px ({lbl}): {res}"

    # Simulate mouse drag gesture over CTA button & card at desktop and mobile
    for w in (1280, 360):
        page.set_viewport_size({"width": w, "height": 900})
        page.wait_for_timeout(50)
        box = page.locator(".founder-callout-btn").bounding_box()
        assert box is not None
        cx = box["x"] + box["width"] / 2
        cy = box["y"] + box["height"] / 2
        page.mouse.move(cx, cy)
        page.mouse.down()
        page.mouse.move(cx - 120, cy + 20, steps=8)
        page.mouse.up()
        post_drag = page.evaluate("""() => {
            const card = document.querySelector('.founder-callout-card');
            const btn = card.querySelector('.founder-callout-btn');
            const cr = card.getBoundingClientRect();
            const br = btn.getBoundingClientRect();
            return {
                scrollW: card.scrollWidth,
                clientW: card.clientWidth,
                btnInside: br.left >= cr.left + 4 && br.right <= cr.right - 4,
            };
        }""")
        assert post_drag["scrollW"] <= post_drag["clientW"] and post_drag["btnInside"], f"Layout broke after drag @ {w}px: {post_drag}"


def main():
    handler = functools.partial(BlogSubpathHandler, directory=str(SITE_DIR))
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    base = f"http://127.0.0.1:{port}"
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
            check_page(page, f"{base}/blog/pt/post/caso-meta-muse-brasil-lgpd-cade-agentes-ia/", LABELS_PT)
            check_page(page, f"{base}/blog/post/meta-muse-brazil-lgpd-cade-case-study/", LABELS_EN)
            browser.close()
    finally:
        httpd.shutdown()
    print(f"PASS: Gate UI1 Founder Callout zero clipping/overflow verified across {len(VIEWPORTS)} viewports x 5 rotations (PT + EN) + drag gestures.")


if __name__ == "__main__":
    main()
