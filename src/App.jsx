
import { useEffect, useState } from "react";
import "./index.css";
import SSLogoSection from "./SSLogoSection";
import galleryData from "./galleryData.json";
import AutoHero from "./AutoHero";
import MobileAutoGallery from "./MobileAutoGallery";

// ==========================================
// SS PHOTOGRAPHY & EVENTS
// ==========================================

const PHONE = "7780361274";
const SECOND_PHONE = "9642693812";

const INSTAGRAM =
  "https://www.instagram.com/ss_photography_nellore/";

const YOUTUBE =
  "https://youtube.com/@ssphotographyevents-d9f2p";

const images = Array.isArray(galleryData)
  ? galleryData
  : [];

// ==========================================
// FIVE MAIN PHOTOGRAPHY COLLECTIONS
// ==========================================

const services = [
  {
    id: "weddings",
    number: "01",
    name: "Weddings",
    description:
      "Beautifully capturing every moment of your special day.",
  },
  {
    id: "baby-showers",
    number: "02",
    name: "Baby Showers",
    description:
      "Celebrating the joy, traditions and beginnings.",
  },
  {
    id: "cinematic-photography",
    number: "03",
    name: "Cinematic Photography",
    description:
      "Creative frames, artistic details and cinematic storytelling.",
  },
  {
    id: "baby-kids-milestone-photography",
    number: "04",
    name: "Baby & Kids Milestone Photography",
    description:
      "Newborn memories and every little growing-up moment.",
  },
  {
    id: "traditional-photography",
    number: "05",
    name: "Traditional Photography",
    description:
      "Family, celebrations and timeless traditions.",
  },
];

// ==========================================
// PACKAGE INFORMATION
// ==========================================

const standardCoverage = [
  "Traditional Photography",
  "Traditional Videography",
];

const standardDelivery = [
  "Convera Album – 20 Sheets",
  "Full Video with Pendrive",
  "WhatsApp Invitation",
  "12×18 Photo Frame – 1 No.",
];

const premiumCoverage = [
  "Traditional Photography",
  "Traditional Videography",
  "Candid Photography",
  "Cinematic Videography",
  "Drone Coverage",
  "LED Wall Setup – 6×8 (1 No.)",
  "Audience Videography",
  "Audience Photography",
  "YouTube Live Streaming",
];

const premiumDelivery = [
  "Convera Album – 50 Sheets",
  "Full Data in Hard Disk",
  "Cinematic Promo & Teaser",
  "20×24 Photo Frames – 2 Nos.",
];

// ==========================================
// WHATSAPP LINK COMPONENT
// ==========================================

function WhatsAppLink({
  children,
  message = "Hello SS Photography & Events! I would like to enquire about your photography packages.",
}) {
  const url =
    `https://wa.me/91${PHONE}?text=${encodeURIComponent(message)}`;

  return (
    <a href={url} target="_blank" rel="noreferrer">
      {children}
    </a>
  );
}

// ==========================================
// IMAGE LIGHTBOX
// ==========================================

function ImageLightbox({ items, startIndex, onClose }) {
  const [activeIndex, setActiveIndex] = useState(startIndex);

  const currentImage = items[activeIndex];

  useEffect(() => {
    const handleKeyDown = (event) => {
      if (event.key === "Escape") {
        onClose();
      }

      if (event.key === "ArrowRight") {
        setActiveIndex((current) =>
          (current + 1) % items.length
        );
      }

      if (event.key === "ArrowLeft") {
        setActiveIndex((current) =>
          (current - 1 + items.length) % items.length
        );
      }
    };

    window.addEventListener("keydown", handleKeyDown);

    return () => {
      window.removeEventListener("keydown", handleKeyDown);
    };
  }, [items.length, onClose]);

  if (!currentImage) return null;

  return (
    <div
      className="lightbox image-lightbox"
      role="dialog"
      aria-modal="true"
      aria-label="Photograph viewer"
      onClick={onClose}
    >
      <button
        className="lightbox-close"
        onClick={onClose}
        aria-label="Close photograph"
      >
        ✕
      </button>

      {items.length > 1 && (
        <button
          className="lightbox-nav lightbox-prev"
          onClick={(event) => {
            event.stopPropagation();
            setActiveIndex(
              (activeIndex - 1 + items.length) % items.length
            );
          }}
          aria-label="Previous photograph"
        >
          ‹
        </button>
      )}

      <div
        className="lightbox-content"
        onClick={(event) => event.stopPropagation()}
      >
        <img
          src={currentImage.src}
          alt={currentImage.title || "SS Photography"}
        />

        <h3>{currentImage.title}</h3>

        <span className="lightbox-counter">
          {activeIndex + 1} / {items.length}
        </span>
      </div>

      {items.length > 1 && (
        <button
          className="lightbox-nav lightbox-next"
          onClick={(event) => {
            event.stopPropagation();
            setActiveIndex(
              (activeIndex + 1) % items.length
            );
          }}
          aria-label="Next photograph"
        >
          ›
        </button>
      )}
    </div>
  );
}

// ==========================================
// NAVBAR
// ==========================================

function Navbar() {
  const [menuOpen, setMenuOpen] = useState(false);

  const links = [
    ["HOME", "#home"],
    ["PORTFOLIO", "#portfolio"],
    ["SERVICES", "#services"],
    ["PACKAGES", "#packages"],
    ["ABOUT", "#about"],
    ["CONTACT", "#contact"],
  ];

  return (
    <nav className="navbar">
      <a
        href="#home"
        className="brand"
        onClick={() => setMenuOpen(false)}
      >
        <span className="brand-icon">SS</span>

        <span>
          PHOTOGRAPHY
          <small>& EVENTS</small>
        </span>
      </a>

      <button
        className="menu-btn"
        onClick={() => setMenuOpen(!menuOpen)}
        aria-label="Toggle navigation"
      >
        {menuOpen ? "✕" : "☰"}
      </button>

      <div className={`nav-links ${menuOpen ? "show" : ""}`}>
        {links.map(([name, href]) => (
          <a
            key={name}
            href={href}
            onClick={() => setMenuOpen(false)}
          >
            {name}
          </a>
        ))}

        <a
          href="#contact"
          className="nav-cta"
          onClick={() => setMenuOpen(false)}
        >
          LET'S CONNECT ↗
        </a>
      </div>
    </nav>
  );
}

// ==========================================
// PORTFOLIO - ALL ORGANIZED PHOTOGRAPHS
// ==========================================

function Portfolio() {
  const [filter, setFilter] = useState("All");
  const [lightbox, setLightbox] = useState(null);

  const filters = [
    "All",
    ...services.map((service) => service.name),
  ];

  const filteredImages =
    filter === "All"
      ? images
      : images.filter(
          (image) => image.category === filter
        );

  return (
    <section className="section portfolio" id="portfolio">
      <div className="section-top">
        <div>
          <span className="eyebrow">01 — SELECTED WORK</span>

          <h2>
            Stories in
            <br />
            <em>Frames.</em>
          </h2>
        </div>

        <p>
          Every celebration has a story worth remembering.
          Explore the moments captured by SS Photography & Events.
        </p>
      </div>

      <div className="filters">
        {filters.map((category) => (
          <button
            key={category}
            className={filter === category ? "active" : ""}
            onClick={() => setFilter(category)}
          >
            {category.toUpperCase()}
          </button>
        ))}
      </div>

      {filteredImages.length > 0 ? (
        <div className="gallery">
          {filteredImages.map((image, index) => (
            <div
              className="gallery-item"
              key={image.id}
              role="button"
              tabIndex={0}
              onClick={() =>
                setLightbox({
                  items: filteredImages,
                  startIndex: index,
                })
              }
              onKeyDown={(event) => {
                if (
                  event.key === "Enter" ||
                  event.key === " "
                ) {
                  event.preventDefault();

                  setLightbox({
                    items: filteredImages,
                    startIndex: index,
                  });
                }
              }}
            >
              <img
                src={image.src}
                alt={image.title || image.category}
                loading="lazy"
              />

              <div className="gallery-caption">
                <span>{image.category?.toUpperCase()}</span>
                <h3>{image.title}</h3>
                <span>↗</span>
              </div>
            </div>
          ))}
        </div>
      ) : (
        <p className="empty-gallery">
          No photographs have been added to this collection yet.
        </p>
      )}

      <p className="portfolio-total">
        SHOWING {filteredImages.length} PHOTOGRAPHS
      </p>

      {lightbox && (
        <ImageLightbox
          items={lightbox.items}
          startIndex={lightbox.startIndex}
          onClose={() => setLightbox(null)}
        />
      )}
    </section>
  );
}

// ==========================================
// WHAT WE DO - CLICKABLE PHOTO GALLERIES
// ==========================================

function Services() {
  const [selectedService, setSelectedService] = useState(null);
  const [lightbox, setLightbox] = useState(null);

  const serviceImages = selectedService
    ? images.filter(
        (image) =>
          image.serviceId === selectedService.id
      )
    : [];

  const closeGallery = () => {
    setSelectedService(null);
    setLightbox(null);
  };

  return (
    <section className="section services" id="services">
      <div className="section-top">
        <div>
          <span className="eyebrow">02 — WHAT WE DO</span>

          <h2>
            Crafted with
            <br />
            <em>Passion.</em>
          </h2>
        </div>

        <p>
          Every photograph has a moment behind it.
          Explore our collections and discover the stories
          captured by SS Photography & Events.
        </p>
      </div>

      <div className="service-list">
        {services.map((service) => {
          const count = images.filter(
            (image) =>
              image.serviceId === service.id
          ).length;

          return (
            <button
              type="button"
              className="service-row"
              key={service.id}
              onClick={() => setSelectedService(service)}
            >
              <span className="service-number">
                {service.number}
              </span>

              <h3>{service.name}</h3>

              <p>{service.description}</p>

              <span className="service-count">
                {count} PHOTOS
              </span>

              <span className="service-arrow">↗</span>
            </button>
          );
        })}
      </div>

      {selectedService && (
        <div
          className="service-gallery-backdrop"
          role="dialog"
          aria-modal="true"
          aria-label={`${selectedService.name} gallery`}
          onClick={closeGallery}
        >
          <div
            className="service-gallery-panel"
            onClick={(event) => event.stopPropagation()}
          >
            <div className="service-gallery-header">
              <div>
                <span className="eyebrow">
                  SS PHOTOGRAPHY & EVENTS
                </span>

                <h2>
                  {selectedService.name}
                  <span className="service-title-dot">.</span>
                </h2>

                <p>
                  EXPLORE OUR COLLECTION
                  {" · "}
                  {serviceImages.length} PHOTOGRAPHS
                </p>
              </div>

              <button
                className="service-gallery-close"
                onClick={closeGallery}
                aria-label="Close gallery"
              >
                ✕
              </button>
            </div>

            {serviceImages.length > 0 ? (
              <div className="service-gallery-grid">
                {serviceImages.map((image, index) => (
                  <button
                    type="button"
                    className="service-gallery-photo"
                    key={image.id}
                    onClick={() =>
                      setLightbox({
                        items: serviceImages,
                        startIndex: index,
                      })
                    }
                  >
                    <img
                      src={image.src}
                      alt={image.title || selectedService.name}
                      loading="lazy"
                    />

                    <span>VIEW PHOTO ↗</span>
                  </button>
                ))}
              </div>
            ) : (
              <p className="empty-gallery">
                No photographs have been added to this collection yet.
              </p>
            )}
          </div>
        </div>
      )}

      {lightbox && (
        <ImageLightbox
          items={lightbox.items}
          startIndex={lightbox.startIndex}
          onClose={() => setLightbox(null)}
        />
      )}
    </section>
  );
}

// ==========================================
// PACKAGE CARD
// ==========================================

function PackageCard({ premium = false }) {
  const coverage = premium
    ? premiumCoverage
    : standardCoverage;

  const delivery = premium
    ? premiumDelivery
    : standardDelivery;

  const title = premium ? "Premium" : "Standard";

  const message =
    `Hello SS Photography & Events! I am interested in your ${title} Package per section. Please share more details.`;

  return (
    <div className="package-card">
      <span className="eyebrow">
        {premium
          ? "THE COMPLETE EXPERIENCE"
          : "THE ESSENTIAL COLLECTION"}
      </span>

      <h3>{title} Package</h3>

      <p>PER SECTION ONLY</p>

      <div className="package-grid">
        <div className="package-column">
          <span className="eyebrow">FUNCTION COVERAGE</span>

          {coverage.map((item, index) => (
            <div key={item}>
              <span>
                {String(index + 1).padStart(2, "0")}.
              </span>
              {item}
            </div>
          ))}
        </div>

        <div className="package-column">
          <span className="eyebrow">DELIVERY DETAILS</span>

          {delivery.map((item) => (
            <div key={item}>
              <span>✧</span>
              {item}
            </div>
          ))}
        </div>
      </div>

      <div className="package-customization">
        <h4>MAKE IT YOUR OWN</h4>

        <p>
          Customers can add or remove services according to
          their requirements. Each function section will be
          charged separately.
        </p>
      </div>

      <WhatsAppLink message={message}>
        <span className="gold-button">
          ENQUIRE ABOUT THIS PACKAGE ↗
        </span>
      </WhatsAppLink>
    </div>
  );
}

// ==========================================
// PACKAGES
// ==========================================

function Packages() {
  const [activePackage, setActivePackage] = useState("Standard");

  return (
    <section className="section packages" id="packages">
      <div className="section-top">
        <div>
          <span className="eyebrow">03 — OUR COLLECTIONS</span>

          <h2>
            Moments
            <br />
            <em>Preserved.</em>
          </h2>
        </div>

        <p>
          Thoughtfully designed photography collections
          for your special celebrations.
        </p>
      </div>

      <p className="package-note">
        Choose the collection that suits your celebration.
        Every package is charged per function section.
        Customize it according to your needs.
      </p>

      <div className="package-tabs">
        {["Standard", "Premium"].map((item) => (
          <button
            key={item}
            className={activePackage === item ? "active" : ""}
            onClick={() => setActivePackage(item)}
          >
            {item.toUpperCase()} COLLECTION
          </button>
        ))}
      </div>

      <PackageCard
        premium={activePackage === "Premium"}
      />

      <p className="package-disclaimer">
        For pricing and customized requirements, please contact us.
      </p>
    </section>
  );
}

// ==========================================
// CAMERA EXPERIENCE - UNCHANGED
// ==========================================

function CameraExperience() {
  return <SSLogoSection />;
}

// ==========================================
// ABOUT
// ==========================================

function About() {
  return (
    <section className="section about" id="about">
      <div className="about-image">
        <img
          src="/images/about.jpg"
          alt="SS Photography wedding photography"
          loading="lazy"
        />
      </div>

      <div className="about-copy">
        <span className="eyebrow">04 — OUR STORY</span>

        <h2>
          More than
          <br />
          just <em>pictures.</em>
        </h2>

        <p>
          At SS Photography & Events, we believe every celebration
          deserves to be remembered beautifully.
          From meaningful traditions to spontaneous smiles,
          every moment tells a story.
        </p>

        <p>
          Through photography, videography and cinematic
          storytelling, we turn your special occasions into
          memories you can revisit for a lifetime.
        </p>

        <WhatsAppLink>
          <span className="text-link">
            LET'S CREATE MEMORIES ↗
          </span>
        </WhatsAppLink>
      </div>
    </section>
  );
}

// ==========================================
// CONTACT
// ==========================================

function Contact() {
  const [form, setForm] = useState({
    name: "",
    phone: "",
    event: "",
    date: "",
    message: "",
  });

  const handleChange = (event) => {
    setForm((previous) => ({
      ...previous,
      [event.target.name]: event.target.value,
    }));
  };

  const handleSubmit = (event) => {
    event.preventDefault();

    const message = `
Hello SS Photography & Events!

Name: ${form.name}
Phone: ${form.phone}
Event: ${form.event}
Event Date: ${form.date}
Message: ${form.message}

I would like to enquire about your photography services.
    `;

    window.open(
      `https://wa.me/91${PHONE}?text=${encodeURIComponent(message)}`,
      "_blank",
      "noopener,noreferrer"
    );
  };

  return (
    <section className="section contact" id="contact">
      <span className="eyebrow">05 — GET IN TOUCH</span>

      <h2>
        Let's make
        <br />
        <em>memories.</em>
      </h2>

      <div className="contact-grid">
        <div className="contact-info">
          <p>
            Have a celebration coming up?
            Tell us about your special day.
            Let's create something unforgettable together.
          </p>

          <a href={`tel:+91${PHONE}`}>
            ☎ &nbsp; +91 77803 61274
          </a>

          <a href={`tel:+91${SECOND_PHONE}`}>
            ☎ &nbsp; +91 96426 93812
          </a>

          <p className="address">
            <strong>VISIT OUR STUDIO</strong>
            <br /><br />
            D.No. 24-5-107/1,
            <br />
            Tekka Mitta, Near Under Bridge,
            <br />
            Magunta Layout,
            <br />
            Beside Mahalakshmi Ammavari Temple,
            <br />
            Nellore – 524003,
            Andhra Pradesh, India.
          </p>

          <div className="socials">
            <a
              href={INSTAGRAM}
              target="_blank"
              rel="noreferrer"
            >
              ◎ INSTAGRAM ↗
            </a>

            <a
              href={YOUTUBE}
              target="_blank"
              rel="noreferrer"
            >
              ▶ YOUTUBE ↗
            </a>
          </div>
        </div>

        <form
          className="booking-form"
          onSubmit={handleSubmit}
        >
          <input
            name="name"
            placeholder="YOUR NAME"
            value={form.name}
            onChange={handleChange}
            required
          />

          <input
            name="phone"
            type="tel"
            placeholder="YOUR PHONE NUMBER"
            value={form.phone}
            onChange={handleChange}
            required
          />

          <select
            name="event"
            value={form.event}
            onChange={handleChange}
            required
          >
            <option value="">SELECT YOUR EVENT</option>
            <option>Wedding</option>
            <option>Engagement</option>
            <option>Reception</option>
            <option>Baby Shower</option>
            <option>Baby & Kids Photoshoot</option>
            <option>Pre Wedding</option>
            <option>Birthday</option>
            <option>Other Event</option>
          </select>

          <input
            type="date"
            name="date"
            value={form.date}
            onChange={handleChange}
          />

          <textarea
            name="message"
            placeholder="TELL US ABOUT YOUR EVENT..."
            value={form.message}
            onChange={handleChange}
          />

          <button
            className="gold-button"
            type="submit"
          >
            SEND ENQUIRY THROUGH WHATSAPP ↗
          </button>
        </form>
      </div>
    </section>
  );
}

// ==========================================
// FOOTER
// ==========================================

function Footer() {
  return (
    <footer>
      <div className="footer-brand">
        SS
        <span>PHOTOGRAPHY & EVENTS</span>
      </div>

      <p>EVERY FRAME HOLDS A STORY.</p>

      <p>
        © {new Date().getFullYear()} SS PHOTOGRAPHY & EVENTS.
      </p>
    </footer>
  );
}

// ==========================================
// ORIGINAL FLOATING WHATSAPP BUTTON
// ==========================================

function FloatingWhatsApp() {
  const message =
    "Hello SS Photography & Events! I would like to enquire.";

  return (
    <a
      className="floating-whatsapp"
      href={`https://wa.me/91${PHONE}?text=${encodeURIComponent(message)}`}
      target="_blank"
      rel="noreferrer"
      aria-label="Chat on WhatsApp"
      title="Chat on WhatsApp"
    >
      <svg
        viewBox="0 0 32 32"
        width="32"
        height="32"
        fill="currentColor"
        aria-hidden="true"
      >
        <path d="M16.01 3C8.84 3 3.01 8.83 3.01 16c0 2.29.6 4.53 1.74 6.5L3 29l6.66-1.72A12.94 12.94 0 0 0 16.01 29C23.18 29 29 23.17 29 16S23.18 3 16.01 3Zm0 23.83c-2.05 0-4.05-.55-5.8-1.6l-.42-.25-3.95 1.02 1.05-3.85-.28-.44a10.78 10.78 0 1 1 9.4 5.12Zm5.92-8.08c-.32-.16-1.87-.92-2.16-1.03-.29-.11-.5-.16-.71.16-.21.32-.81 1.03-.99 1.24-.18.21-.37.24-.69.08-.32-.16-1.34-.5-2.55-1.58-.94-.84-1.57-1.88-1.75-2.2-.18-.32-.02-.49.14-.65.14-.14.32-.37.48-.55.16-.18.21-.32.32-.53.11-.21.05-.4-.03-.56-.08-.16-.71-1.71-.97-2.34-.25-.61-.51-.53-.7-.54h-.6c-.21 0-.55.08-.84.4-.29.32-1.1 1.08-1.1 2.63 0 1.55 1.13 3.05 1.29 3.26.16.21 2.22 3.39 5.38 4.75.75.32 1.34.52 1.8.67.76.24 1.46.21 2 .13.61-.09 1.87-.76 2.13-1.5.26-.74.26-1.37.18-1.5-.08-.13-.29-.21-.61-.37Z" />
      </svg>
    </a>
  );
}

// ==========================================
// MAIN APPLICATION
// ==========================================

export default function App() {
  return (
    <>
      <Navbar />

      <main>
        <AutoHero />
        <MobileAutoGallery />
        <Services />
        <Packages />
        <CameraExperience />
        <About />
        <Contact />
      </main>

      <Footer />

      <FloatingWhatsApp />
    </>
  );
}
