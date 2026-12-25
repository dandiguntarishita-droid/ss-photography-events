
from pathlib import Path
import re
import sys

BASE = Path(__file__).resolve().parent
APP = BASE / "src" / "App.jsx"
COMPONENT = BASE / "src" / "SSLogoSection.jsx"

if not APP.exists():
    sys.exit("ERROR: src/App.jsx not found.")

if not COMPONENT.exists():
    sys.exit("ERROR: SSLogoSection.jsx not found.")

code = APP.read_text(encoding="utf-8")

# Remove old camera component imports.
code = re.sub(
    r"^import\s+CameraExperience3D\s+from\s+['\"].*?['\"];\s*\n",
    "",
    code,
    flags=re.MULTILINE
)

code = re.sub(
    r"^import\s+CameraExperience\s+from\s+['\"].*?['\"];\s*\n",
    "",
    code,
    flags=re.MULTILINE
)

# Add the official logo component import.
logo_import = 'import SSLogoSection from "./SSLogoSection";'

if logo_import not in code:
    css_import = 'import "./index.css";'

    if css_import not in code:
        sys.exit("Could not find CSS import.")

    code = code.replace(
        css_import,
        css_import + "\n" + logo_import,
        1
    )

# Replace the displayed camera component.
if "<CameraExperience3D />" in code:
    code = code.replace(
        "<CameraExperience3D />",
        "<SSLogoSection />",
        1
    )

elif "<CameraExperience />" in code:
    code = code.replace(
        "<CameraExperience />",
        "<SSLogoSection />",
        1
    )

elif "<SSLogoSection />" not in code:
    sys.exit(
        "No camera section found in App.jsx. "
        "No changes saved."
    )

APP.write_text(code, encoding="utf-8")

print("----------------------------------")
print("SS PHOTOGRAPHY & EVENTS")
print("----------------------------------")
print("Old camera removed from homepage.")
print("Official logo section connected.")
print("Other website sections preserved.")
print("----------------------------------")
