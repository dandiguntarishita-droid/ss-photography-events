
from pathlib import Path
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parent
PUBLIC = BASE / "public"
SITEMAP = PUBLIC / "sitemap.xml"

PUBLIC.mkdir(parents=True, exist_ok=True)

content = """<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://ss-photography-events.onrender.com/</loc>
  </url>
</urlset>"""

# Write XML directly without a declaration or BOM.
SITEMAP.write_bytes(content.encode("utf-8"))

# Validate the generated sitemap.
ET.parse(SITEMAP)

print("--------------------------------")
print("SITEMAP CREATED SUCCESSFULLY")
print("--------------------------------")
print("XML validation: PASSED")
print("XML declaration: Removed")
print(f"File: {SITEMAP}")
print("--------------------------------")
