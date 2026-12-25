
import { useEffect, useState } from "react";
import galleryData from "./galleryData.json";

const FEATURED_IDS = [2, 11, 65, 60];

const slides = FEATURED_IDS
  .map((id) =>
    galleryData.find((image) => Number(image.id) === id)
  )
  .filter(Boolean);

const homepageSlides = slides.length
  ? slides
  : [{
      src: "/images/hero.jpg",
      title: "Every Frame Holds a Story",
      category: "SS PHOTOGRAPHY & EVENTS",
    }];

export default function AutoHero() {
  const [activeIndex, setActiveIndex] = useState(0);

  useEffect(() => {
    if (homepageSlides.length < 2) return;

    const timer = window.setInterval(() => {
      setActiveIndex((current) =>
        (current + 1) % homepageSlides.length
      );
    }, 6000);

    return () => window.clearInterval(timer);
  }, []);

  const current = homepageSlides[activeIndex];

  return (
    <section className="hero" id="home">
      <div className="hero-image hero-slideshow">
        <img
          key={current.src}
          className="hero-slide-current"
          src={current.src}
          alt={current.title || "SS Photography"}
        />
      </div>

      <div className="hero-overlay" />

      <div className="hero-content">
        <p>✧ &nbsp; NELLORE · INDIA</p>

        <h1>
          Every Frame
          <br />
          Holds a <em>Story.</em>
        </h1>

        <div className="hero-bottom">
          <span>
            CAPTURING THE MOMENTS THAT
            <br />
            LIVE FOREVER.
          </span>

          <a href="#portfolio" className="explore-btn">
            EXPLORE OUR WORK <span>↗</span>
          </a>
        </div>
      </div>

      <div className="hero-index">
        {String(activeIndex + 1).padStart(2, "0")}
        {" / "}
        {String(homepageSlides.length).padStart(2, "0")}
      </div>

      <a href="#portfolio" className="scroll-indicator">
        <span>SCROLL TO EXPLORE</span>
        <span>↓</span>
      </a>

      <div className="hero-slide-caption">
        {current.category || "SS PHOTOGRAPHY & EVENTS"}
      </div>
    </section>
  );
}
