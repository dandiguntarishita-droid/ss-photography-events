
import { useEffect, useState } from "react";
import galleryData from "./galleryData.json";

const categories = [
  "All",
  "Weddings",
  "Baby Showers",
  "Cinematic Photography",
  "Baby & Kids Milestone Photography",
  "Traditional Photography",
];

function PhotoLightbox({ items, startIndex, onClose }) {
  const [activeIndex, setActiveIndex] = useState(startIndex);

  useEffect(() => {
    const handleKeyDown = (event) => {
      if (event.key === "Escape") onClose();

      if (event.key === "ArrowRight") {
        setActiveIndex((index) => (index + 1) % items.length);
      }

      if (event.key === "ArrowLeft") {
        setActiveIndex(
          (index) => (index - 1 + items.length) % items.length
        );
      }
    };

    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [items.length, onClose]);

  const image = items[activeIndex];

  if (!image) return null;

  return (
    <div
      className="lightbox image-lightbox"
      role="dialog"
      aria-modal="true"
      onClick={onClose}
    >
      <button
        className="lightbox-close"
        onClick={onClose}
        aria-label="Close image"
      >
        ✕
      </button>

      {items.length > 1 && (
        <button
          className="lightbox-nav"
          onClick={(event) => {
            event.stopPropagation();
            setActiveIndex(
              (activeIndex - 1 + items.length) % items.length
            );
          }}
          aria-label="Previous image"
        >
          ‹
        </button>
      )}

      <div
        className="lightbox-content"
        onClick={(event) => event.stopPropagation()}
      >
        <img src={image.src} alt={image.title || image.category} />
        <h3>{image.title}</h3>
        <span className="lightbox-counter">
          {activeIndex + 1} / {items.length}
        </span>
      </div>

      {items.length > 1 && (
        <button
          className="lightbox-nav"
          onClick={(event) => {
            event.stopPropagation();
            setActiveIndex((activeIndex + 1) % items.length);
          }}
          aria-label="Next image"
        >
          ›
        </button>
      )}
    </div>
  );
}

export default function MobileAutoGallery() {
  const [filter, setFilter] = useState("All");
  const [lightbox, setLightbox] = useState(null);

  const filteredImages =
    filter === "All"
      ? galleryData
      : galleryData.filter((image) => image.category === filter);

  // Alternate photographs between the two columns.
  const leftPhotos = filteredImages.filter(
    (_, index) => index % 2 === 0
  );

  const rightPhotos = filteredImages.filter(
    (_, index) => index % 2 !== 0
  );

  // Keep both columns populated, even with a small collection.
  const rightColumn =
    rightPhotos.length > 0 ? rightPhotos : leftPhotos;

  const openPhoto = (image) => {
    const index = filteredImages.findIndex(
      (item) => item.id === image.id
    );

    setLightbox({
      items: filteredImages,
      startIndex: index,
    });
  };

  const renderPhotoGroup = (photoList, groupName) => (
    <div className="mobile-auto-group" key={groupName}>
      {photoList.map((image) => (
        <button
          type="button"
          className="mobile-auto-photo"
          key={`${groupName}-${image.id}`}
          onClick={() => openPhoto(image)}
          aria-label={`View ${image.title || image.category}`}
        >
          <img
            src={image.src}
            alt={image.title || image.category}
            loading="eager"
            draggable="false"
          />

          <span>{image.category}</span>
        </button>
      ))}
    </div>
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
        {categories.map((category) => (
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
        <>
          {/* Desktop: regular photo grid */}
          <div className="gallery desktop-portfolio-gallery">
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

          {/* Mobile: two opposite-moving vertical columns */}
          <div className="mobile-auto-gallery">
            <div className="mobile-auto-column">
              <div className="mobile-auto-track mobile-auto-up">
                {renderPhotoGroup(leftPhotos, "left-first")}
                {renderPhotoGroup(leftPhotos, "left-second")}
              </div>
            </div>

            <div className="mobile-auto-column">
              <div className="mobile-auto-track mobile-auto-down">
                {renderPhotoGroup(rightColumn, "right-first")}
                {renderPhotoGroup(rightColumn, "right-second")}
              </div>
            </div>
          </div>
        </>
      ) : (
        <p className="empty-gallery">
          No photographs have been added to this collection yet.
        </p>
      )}

      <p className="portfolio-total">
        SHOWING {filteredImages.length} PHOTOGRAPHS
      </p>

      {lightbox && (
        <PhotoLightbox
          items={lightbox.items}
          startIndex={lightbox.startIndex}
          onClose={() => setLightbox(null)}
        />
      )}
    </section>
  );
}
