from pathlib import Path
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parent
PUBLIC = BASE / "public"
SITEMAP = PUBLIC / "sitemap.xml"

PUBLIC.mkdir(parents=True, exist_ok=True)

# No blank lines, spaces or BOM before the XML declaration.
content = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://ss-photography-events.onrender.com/</loc>
    <lastmod>2026-12-25</lastmod>
  </url>
</urlset>
"""

# Write UTF-8 without a BOM.
SITEMAP.write_bytes(content.encode("utf-8"))

# Validate the XML before deployment.
try:
    ET.parse(SITEMAP)
    print("----------------------------------")
    print("SITEMAP FIXED SUCCESSFULLY!")
    print("----------------------------------")
    print("File: public/sitemap.xml")
    print("XML syntax: VALID")
    print("Leading whitespace: NONE")
    print("UTF-8 BOM: NONE")
    print("----------------------------------")
except ET.ParseError as error:
    print(f"Sitemap validation failed: {error}")
    raise SystemExit(1)
