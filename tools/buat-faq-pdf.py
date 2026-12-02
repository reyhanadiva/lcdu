#!/usr/bin/env python3
"""Buat assets/dokumen/LCDU-Tanya-Jawab.pdf dari tools/faq-pdf/tanya-jawab.html (Chromium lewat Playwright).

Jalankan dari akar repo:  python3 tools/buat-faq-pdf.py
Butuh: pip install playwright && playwright install chromium (sekali).
Ubah ISI di tanya-jawab.html, lalu jalankan ulang skrip ini. Tautan di FAQ index.html tidak perlu diubah.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright

AKAR = Path(__file__).resolve().parent.parent
SUMBER = AKAR / "tools" / "faq-pdf" / "tanya-jawab.html"
HASIL = AKAR / "assets" / "dokumen" / "LCDU-Tanya-Jawab.pdf"

HASIL.parent.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.goto(SUMBER.as_uri(), wait_until="networkidle")
    pg.evaluate("document.fonts.ready")
    pg.pdf(path=str(HASIL), format="A4", print_background=True, prefer_css_page_size=True)
    b.close()
print(f"{HASIL.relative_to(AKAR)}  {HASIL.stat().st_size // 1024} KB")
