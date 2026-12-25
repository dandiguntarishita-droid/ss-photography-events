
from pathlib import Path

app_file = Path("src/App.jsx")

if not app_file.exists():
    raise SystemExit("src/App.jsx was not found.")

code = app_file.read_text(encoding="utf-8")

import_line = 'import AutoHero from "./AutoHero";'

if import_line not in code:
    if 'import "./index.css";' not in code:
        raise SystemExit("Could not locate the CSS import.")

    code = code.replace(
        'import "./index.css";',
        'import "./index.css";\n' + import_line,
        1
    )

if "<Hero />" in code:
    code = code.replace("<Hero />", "<AutoHero />", 1)
elif "<AutoHero />" not in code:
    raise SystemExit("Could not find the homepage Hero component.")

app_file.write_text(code, encoding="utf-8")

print("Homepage slideshow connected successfully!")
