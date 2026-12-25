
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parent
SRC = BASE / "src"

APP = SRC / "App.jsx"
CSS = SRC / "index.css"
COMPONENT = SRC / "CameraExperience3D.jsx"

if not APP.exists() or not CSS.exists():
    sys.exit("ERROR: App.jsx or index.css is missing.")

# ==========================================
# 1. CREATE THE CAMERA COMPONENT
# ==========================================

CAMERA_COMPONENT = r'''
export default function CameraExperience3D() {
  return (
    <section className="camera-section ss-camera-section">
      <div className="ss-camera-glow" />

      <div className="ss-camera-layout">

        <div className="ss-camera-scene">
          <div className="ss-camera-shadow" />

          <div className="ss-camera-model">
            <div className="ss-camera-body">

              <div className="ss-camera-prism">
                <div className="ss-camera-prism-glass" />
              </div>

              <div className="ss-camera-flash" />
              <div className="ss-camera-shutter" />

              <div className="ss-camera-brand">SS</div>
              <div className="ss-camera-brand-caption">
                PHOTOGRAPHY
              </div>

              <div className="ss-camera-grip">
                <span />
                <span />
                <span />
                <span />
                <span />
              </div>

              <div className="ss-camera-lens">
                <div className="ss-lens-ring ss-lens-ring-one" />
                <div className="ss-lens-ring ss-lens-ring-two" />
                <div className="ss-lens-ring ss-lens-ring-three" />

                <div className="ss-lens-glass">
                  <div className="ss-lens-inner">
                    <div className="ss-lens-reflection" />
                  </div>
                </div>

                <span className="ss-lens-marking">
                  50mm · 1:1.8
                </span>
              </div>

              <div className="ss-camera-control">
                <span />
                <span />
                <span />
              </div>

            </div>
          </div>
        </div>

        <div className="ss-camera-copy">
          <span className="eyebrow">
            THE ART OF REMEMBERING
          </span>

          <h2>
            Your moments.
            <br />
            <em>Our perspective.</em>
          </h2>

          <div className="ss-camera-divider" />

          <p>
            Some moments deserve to be remembered forever.
            Through our lens, every smile, celebration and
            emotion becomes a timeless story.
          </p>

          <a href="#portfolio" className="ss-camera-link">
            EXPLORE OUR WORK ↗
          </a>
        </div>

      </div>
    </section>
  );
}
'''

COMPONENT.write_text(
    CAMERA_COMPONENT.strip() + "\n",
    encoding="utf-8"
)

# ==========================================
# 2. CONNECT COMPONENT TO APP.JSX
# ==========================================

app_code = APP.read_text(encoding="utf-8")

camera_import = 'import CameraExperience3D from "./CameraExperience3D";'

if camera_import not in app_code:
    css_import = 'import "./index.css";'

    if css_import not in app_code:
        sys.exit("Could not find the CSS import in App.jsx.")

    app_code = app_code.replace(
        css_import,
        css_import + "\n" + camera_import,
        1
    )

if "<CameraExperience3D />" not in app_code:
    if "<CameraExperience />" in app_code:
        app_code = app_code.replace(
            "<CameraExperience />",
            "<CameraExperience3D />",
            1
        )
    elif "<About />" in app_code:
        app_code = app_code.replace(
            "<About />",
            "<CameraExperience3D />\n        <About />",
            1
        )
    else:
        sys.exit(
            "Could not locate the camera or About section "
            "in App.jsx. The file was not saved."
        )

APP.write_text(app_code, encoding="utf-8")

# ==========================================
# 3. ADD COMPLETE CAMERA STYLING
# ==========================================

CAMERA_CSS = r'''

/* ==========================================
   SS CAMERA 3D INSTALLER - FINAL
========================================== */

.ss-camera-section {
  position: relative !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  width: 100%;
  min-height: 560px !important;
  padding: 75px 6% !important;
  overflow: hidden !important;
  background:
    radial-gradient(ellipse at 24% 50%, rgba(153,111,57,.18), transparent 42%),
    linear-gradient(110deg,#111 0%,#191613 52%,#101010 100%) !important;
}

.ss-camera-glow {
  position: absolute;
  width: 380px;
  height: 380px;
  left: 12%;
  top: 50%;
  transform: translateY(-50%);
  border-radius: 50%;
  background: rgba(193,147,81,.15);
  filter: blur(85px);
  pointer-events: none;
}

.ss-camera-layout {
  position: relative;
  z-index: 2;
  width: min(1120px,100%);
  margin: auto;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: clamp(35px,7vw,100px);
  align-items: center;
}

.ss-camera-scene {
  position: relative;
  width: 100%;
  height: 390px;
  display: flex;
  align-items: center;
  justify-content: center;
  perspective: 1100px;
}

.ss-camera-shadow {
  position: absolute;
  width: 300px;
  height: 42px;
  bottom: 48px;
  left: 50%;
  transform: translateX(-50%);
  border-radius: 50%;
  background: rgba(0,0,0,.8);
  filter: blur(23px);
  animation: ssCameraShadow 5s ease-in-out infinite;
}

.ss-camera-model {
  position: relative;
  width: 390px;
  height: 290px;
  transform-style: preserve-3d;
  transform: rotateY(-17deg) rotateX(7deg) rotateZ(-2deg);
  animation: ssCameraFloat 6s ease-in-out infinite;
}

.ss-camera-body {
  position: absolute;
  width: 340px;
  height: 195px;
  left: 24px;
  top: 48px;
  border-radius: 27px;
  background: linear-gradient(
    145deg,#66615a 0%,#292827 25%,#101010 72%,#39332a 100%
  );
  border: 1px solid rgba(218,185,125,.7);
  box-shadow:
    inset 0 2px 5px rgba(255,255,255,.3),
    inset -9px -8px 19px rgba(0,0,0,.75),
    15px 22px 40px rgba(0,0,0,.75),
    0 0 28px rgba(190,147,83,.15);
  transform-style: preserve-3d;
}

/* TOP VIEWFINDER */

.ss-camera-prism {
  position: absolute;
  width: 112px;
  height: 51px;
  top: -42px;
  left: 108px;
  clip-path: polygon(15% 0,85% 0,100% 100%,0 100%);
  background: linear-gradient(115deg,#9c9487,#3d3934 45%,#151515);
  transform: translateZ(5px);
}

.ss-camera-prism-glass {
  position: absolute;
  width: 52px;
  height: 20px;
  left: 30px;
  top: 8px;
  background: linear-gradient(135deg,#75939c,#172630 65%,#a98756);
  border: 2px solid #8e8068;
}

/* FLASH AND SHUTTER */

.ss-camera-flash {
  position: absolute;
  width: 60px;
  height: 22px;
  left: 23px;
  top: 22px;
  border-radius: 5px;
  background: linear-gradient(180deg,#c7c1b5,#48433b);
  box-shadow: inset 0 2px 3px rgba(255,255,255,.4),0 3px 8px #0008;
  transform: translateZ(7px);
}

.ss-camera-shutter {
  position: absolute;
  width: 23px;
  height: 12px;
  top: -10px;
  right: 55px;
  border-radius: 8px 8px 3px 3px;
  background: linear-gradient(#c2ad85,#595044);
  border: 1px solid #a98b5a;
  transform: translateZ(5px);
}

/* SS BRAND */

.ss-camera-brand {
  position: absolute;
  left: 24px;
  bottom: 19px;
  color: #d3b67f;
  font-family: Georgia,serif;
  font-size: 18px;
  letter-spacing: 2px;
  text-shadow: 0 2px 4px #000;
}

.ss-camera-brand-caption {
  position: absolute;
  left: 66px;
  bottom: 24px;
  color: #b9ab90;
  font-size: 7px;
  letter-spacing: 2px;
}

/* CAMERA GRIP */

.ss-camera-grip {
  position: absolute;
  width: 38px;
  height: 137px;
  right: 8px;
  top: 29px;
  border-radius: 6px 17px 17px 6px;
  background: linear-gradient(90deg,#161616,#393630,#101010);
  border: 1px solid rgba(196,169,121,.4);
  display: flex;
  flex-direction: column;
  justify-content: space-evenly;
  padding: 10px 5px;
  transform: translateZ(5px);
}

.ss-camera-grip span {
  display: block;
  height: 2px;
  border-radius: 3px;
  background: rgba(212,197,171,.3);
}

/* CAMERA LENS */

.ss-camera-lens {
  position: absolute;
  z-index: 5;
  left: 105px;
  top: 42px;
  width: 160px;
  height: 160px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  background: conic-gradient(
    from 20deg,#b9a17b,#1c1c1c,#77716a,#161616,
    #c5a878,#252525,#b9a17b
  );
  border: 2px solid #bda477;
  box-shadow:
    0 0 0 6px #151515,
    0 0 0 8px #96805c,
    0 0 22px rgba(194,158,101,.25),
    8px 12px 16px rgba(0,0,0,.7);
  transform: translateZ(23px);
}

.ss-lens-ring {
  position: absolute;
  inset: 9px;
  border-radius: 50%;
  border: 3px solid #4d483e;
  box-shadow: inset 0 2px 4px rgba(255,255,255,.25),0 2px 4px #000;
}

.ss-lens-ring-two {
  inset: 20px;
  border: 3px solid #a28b62;
  background: linear-gradient(135deg,#49433a,#141414);
}

.ss-lens-ring-three {
  inset: 33px;
  border: 4px solid #33302b;
}

.ss-lens-glass {
  position: absolute;
  width: 80px;
  height: 80px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  background: radial-gradient(
    circle at 35% 28%,#96bdc8 0%,#436f82 12%,
    #172b43 35%,#080c16 65%,#050609 100%
  );
  border: 2px solid #bda477;
  overflow: hidden;
  box-shadow: inset 0 0 15px rgba(0,0,0,.9),0 0 12px rgba(104,160,190,.22);
}

.ss-lens-inner {
  position: relative;
  width: 29px;
  height: 29px;
  border-radius: 50%;
  background: radial-gradient(circle,#b8dce6 0%,#325c76 25%,#07101c 75%);
  border: 2px solid #667e88;
}

.ss-lens-reflection {
  position: absolute;
  width: 24px;
  height: 10px;
  left: 6px;
  top: 8px;
  border-radius: 50%;
  background: rgba(255,255,255,.5);
  filter: blur(5px);
  transform: rotate(-32deg);
}

.ss-lens-marking {
  position: absolute;
  bottom: 7px;
  color: #e0c99e;
  font-size: 7px;
  letter-spacing: 1.6px;
}

.ss-camera-control {
  position: absolute;
  right: 64px;
  bottom: 25px;
  display: flex;
  gap: 5px;
}

.ss-camera-control span {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: linear-gradient(#d8c6a4,#51442f);
  border: 1px solid #a68a5d;
}

/* FLOATING CAMERA */

@keyframes ssCameraFloat {
  0%,100% {
    transform: translateY(0) rotateY(-17deg) rotateX(7deg) rotateZ(-2deg);
  }
  50% {
    transform: translateY(-17px) rotateY(-11deg) rotateX(9deg) rotateZ(1deg);
  }
}

@keyframes ssCameraShadow {
  0%,100% {
    transform: translateX(-50%) scale(1);
    opacity: .7;
  }
  50% {
    transform: translateX(-50%) scale(.82);
    opacity: .35;
  }
}

/* TEXT */

.ss-camera-copy {
  max-width: 510px;
}

.ss-camera-copy h2 {
  margin: 17px 0;
  color: #f2e5cf;
  font-size: clamp(32px,4.2vw,57px);
  line-height: 1.17;
  font-weight: 400;
}

.ss-camera-copy h2 em {
  color: #d6b779;
}

.ss-camera-divider {
  width: 65px;
  height: 1px;
  margin: 24px 0;
  background: #c9a66b;
}

.ss-camera-copy p {
  max-width: 430px;
  color: #b7b0a5;
  font-size: 14px;
  line-height: 1.9;
}

.ss-camera-link {
  display: inline-block;
  margin-top: 24px;
  color: #d5b477;
  font-size: 11px;
  letter-spacing: 1.8px;
  text-decoration: none;
  transition: color .3s ease;
}

.ss-camera-link:hover {
  color: #fff;
}

/* TABLET AND MOBILE */

@media (max-width:850px) {
  .ss-camera-section {
    min-height: auto !important;
    padding: 65px 22px !important;
  }

  .ss-camera-layout {
    grid-template-columns: 1fr;
    gap: 20px;
  }

  .ss-camera-scene {
    min-height: 330px;
  }

  .ss-camera-copy {
    text-align: center;
    margin: auto;
  }

  .ss-camera-divider {
    margin: 20px auto;
  }

  .ss-camera-copy p {
    margin: auto;
  }
}

@media (max-width:480px) {
  .ss-camera-section {
    padding: 40px 12px !important;
  }

  .ss-camera-scene {
    min-height: 270px;
    overflow: visible;
  }

  .ss-camera-model {
    transform: scale(.85) rotateY(-17deg) rotateX(7deg);
  }

  .ss-camera-copy h2 {
    font-size: 34px;
  }

  .ss-camera-copy p {
    font-size: 13px;
  }
}

@media (prefers-reduced-motion:reduce) {
  .ss-camera-model,
  .ss-camera-shadow {
    animation: none !important;
  }
}
'''

css_code = CSS.read_text(encoding="utf-8")

marker = "SS CAMERA 3D INSTALLER - FINAL"

if marker not in css_code:
    css_code += "\n" + CAMERA_CSS + "\n"
    CSS.write_text(css_code, encoding="utf-8")

# ==========================================
# 4. FINISH
# ==========================================

print("------------------------------------------")
print("SS PHOTOGRAPHY & EVENTS")
print("------------------------------------------")
print("Camera component created.")
print("Camera connected to App.jsx.")
print("Camera styling added to index.css.")
print("------------------------------------------")
print("All three files are ready.")
print("Restart the Vite server to preview.")
print("------------------------------------------")

