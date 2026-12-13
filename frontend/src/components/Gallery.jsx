import { useState } from "react";

// Big image + small thumbnails. Images come from product.images in the JSON.
export default function Gallery({ images, productId }) {
  // Remember the selected image together with the product id, so switching
  // products always starts again from the first image.
  const [selection, setSelection] = useState({ productId, index: 0 });
  const index = selection.productId === productId ? selection.index : 0;
  const current = images[index] ?? images[0];

  return (
    <div className="gallery">
      <img className="gallery-main" src={current.src} alt={current.alt} width="800" height="800" />
      <div className="gallery-thumbs" role="group" aria-label="Product images">
        {images.map((image, i) => (
          <button
            key={image.src}
            type="button"
            className={i === index ? "thumb is-active" : "thumb"}
            aria-label={`Show image ${i + 1}: ${image.alt}`}
            aria-pressed={i === index}
            onClick={() => setSelection({ productId, index: i })}
          >
            <img src={image.src} alt="" width="120" height="120" loading="lazy" />
          </button>
        ))}
      </div>
    </div>
  );
}
