
import { useEffect, useRef, useState } from "react";

const CAMERA_MODEL =
  "https://cdn.mint.gg/owned-artifacts/45f15de2d2c7a75fcec0af6fe8ba571bacf1ff18066f5be2dd3eb19b096226e9";

export default function CameraExperience3D() {
  const sectionRef = useRef(null);
  const resetRef = useRef(null);

  const [visible, setVisible] = useState(false);
  const [capturing, setCapturing] = useState(false);
  const [captured, setCaptured] = useState(false);

  useEffect(() => {
    if (!window.customElements?.get("model-viewer")) {
      const existing = document.querySelector(
        'script[data-ss-model-viewer]'
      );

      if (!existing) {
        const script = document.createElement("script");
        script.type = "module";
        script.src =
          "https://cdn.jsdelivr.net/npm/@google/model-viewer@4.4.0/dist/model-viewer.min.js";
        script.dataset.ssModelViewer = "true";
        document.head.appendChild(script);
      }
    }

    const observer = new IntersectionObserver(
      ([entry]) => {
        setVisible(entry.isIntersecting);
      },
      { threshold: 0.2 }
    );

    if (sectionRef.current) {
      observer.observe(sectionRef.current);
    }

    return () => {
      observer.disconnect();
      window.clearTimeout(resetRef.current);
    };
  }, []);

  function playShutterSound() {
    try {
      const AudioContext =
        window.AudioContext || window.webkitAudioContext;

      if (!AudioContext) return;

      const context = new AudioContext();
      const oscillator = context.createOscillator();
      const gain = context.createGain();

      oscillator.type = "square";
      oscillator.frequency.setValueAtTime(
        1300,
        context.currentTime
      );
      oscillator.frequency.exponentialRampToValueAtTime(
        280,
        context.currentTime + 0.07
      );

      gain.gain.setValueAtTime(
        0.12,
        context.currentTime
      );
      gain.gain.exponentialRampToValueAtTime(
        0.001,
        context.currentTime + 0.1
      );

      oscillator.connect(gain);
      gain.connect(context.destination);

      oscillator.start();
      oscillator.stop(context.currentTime + 0.1);

      oscillator.onended = () => context.close();
    } catch {
      // Continue with the visual shutter effect if audio is unavailable.
    }
  }

  function captureMoment() {
    if (capturing) return;

    setCapturing(true);
    setCaptured(true);

    playShutterSound();

    window.clearTimeout(resetRef.current);

    resetRef.current = window.setTimeout(() => {
      setCapturing(false);
      setCaptured(false);
    }, 1100);
  }

  return (
    <section
      ref={sectionRef}
      className={`real-camera-section ${
        visible ? "camera-visible" : ""
      } ${capturing ? "capture-active" : ""}`}
    >
      <div className="real-camera-background-glow" />

      <div className="real-camera-layout">

        <div className="real-camera-visual">

          <div className="real-camera-light" />

          <div className="real-camera-model-wrap">

            <model-viewer
              className="real-camera-viewer"
              src={CAMERA_MODEL}
              alt="Professional black DSLR camera"
              camera-controls
              auto-rotate={visible}
              rotation-per-second="10deg"
              camera-orbit="25deg 75deg 2.5m"
              field-of-view="30deg"
              shadow-intensity="1.3"
              exposure="1.2"
              environment-image="neutral"
              interaction-prompt="none"
              touch-action="pan-y"
              loading="eager"
            />

            <div className="real-camera-flash" />

          </div>

          <div className="real-camera-floor-shadow" />

          <div className="real-camera-caption">
            SS PHOTOGRAPHY & EVENTS
          </div>

          <button
            type="button"
            className="real-camera-capture"
            onClick={captureMoment}
            disabled={capturing}
          >
            <span className="capture-icon">●</span>
            {captured ? "MOMENT CAPTURED ✓" : "CAPTURE A MOMENT"}
          </button>

        </div>

        <div className="real-camera-copy">
          <span className="eyebrow">
            THE ART OF REMEMBERING
          </span>

          <h2>
            Your moments.
            <br />
            <em>Our perspective.</em>
          </h2>

          <div className="real-camera-divider" />

          <p>
            Some moments deserve to be remembered forever.
            Every smile, every celebration and every emotion
            becomes a beautiful story through our lens.
          </p>

          <div className="real-camera-details">
            <span>01 — DISCOVER</span>
            <span>02 — FOCUS</span>
            <span>03 — CAPTURE</span>
          </div>

          <button
            type="button"
            className="real-camera-text-button"
            onClick={captureMoment}
          >
            <span>✧</span> TAKE A SHOT
          </button>
        </div>

      </div>
    </section>
  );
}
