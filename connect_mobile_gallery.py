
from pathlib import Path

app = Path("src/App.jsx")

if not app.exists():
    raise SystemExit("src/App.jsx not found.")

code = app.read_text(encoding="utf-8")

import_line = 'import MobileAutoGallery from "./MobileAutoGallery";'
auto_hero_import = 'import AutoHero from "./AutoHero";'

if import_line not in code:
    if auto_hero_import not in code:
        raise SystemExit("Could not find AutoHero import.")
    code = code.replace(
        auto_hero_import,
        auto_hero_import + "\n" + import_line,
        1
    )

if "<Portfolio />" in code:
    code = code.replace(
        "<Portfolio />",
        "<MobileAutoGallery />",
        1
    )
elif "<MobileAutoGallery />" not in code:
    raise SystemExit("Could not find Portfolio component in App.jsx.")

app.write_text(code, encoding="utf-8")

print("Mobile automatic gallery connected successfully!")

