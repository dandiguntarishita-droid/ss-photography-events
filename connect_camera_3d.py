
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parent

APP_FILE = BASE / "src" / "App.jsx"
CAMERA_FILE = BASE / "src" / "CameraExperience3D.jsx"

# Check required files
if not APP_FILE.exists():
    sys.exit("ERROR: src/App.jsx not found.")

if not CAMERA_FILE.exists():
    sys.exit(
        "ERROR: src/CameraExperience3D.jsx not found.\n"
        "Create the camera component first."
    )

code = APP_FILE.read_text(encoding="utf-8")

# ==========================================
# ADD CAMERA IMPORT
# ==========================================

camera_import = 'import CameraExperience3D from "./CameraExperience3D";'

if camera_import not in code:

    anchor = 'import AutoHero from "./AutoHero";'

    if anchor in code:
        code = code.replace(
            anchor,
            anchor + "\n" + camera_import,
            1
        )
    else:
        css_import = 'import "./index.css";'

        if css_import not in code:
            sys.exit("Could not find the CSS import.")

        code = code.replace(
            css_import,
            css_import + "\n" + camera_import,
            1
        )

# ==========================================
# REPLACE OLD CAMERA SECTION
# ==========================================

start_marker = "function CameraExperience() {"

end_marker = "// ==========================================\n// ABOUT"

start = code.find(start_marker)

if start == -1:
    sys.exit(
        "Could not find the existing CameraExperience function.\n"
        "App.jsx has not been changed."
    )

end = code.find(end_marker, start)

if end == -1:
    sys.exit(
        "Could not find the ABOUT section after CameraExperience.\n"
        "App.jsx has not been changed."
    )

replacement = """function CameraExperience() {
  return <CameraExperience3D />;
}

"""

code = code[:start] + replacement + code[end:]

# ==========================================
# SAVE UPDATED APP
# ==========================================

APP_FILE.write_text(code, encoding="utf-8")

print("--------------------------------------")
print("SS PHOTOGRAPHY & EVENTS")
print("--------------------------------------")
print("3D CAMERA CONNECTED SUCCESSFULLY!")
print("Camera component: src/CameraExperience3D.jsx")
print("Homepage: src/App.jsx")
print("--------------------------------------")
print("Existing website sections preserved.")
