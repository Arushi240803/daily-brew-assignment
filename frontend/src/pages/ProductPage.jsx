import { useState } from "react";
import Gallery from "../components/Gallery.jsx";
import PriceBlock from "../components/PriceBlock.jsx";
import Stars from "../components/Stars.jsx";
import Benefits from "../components/Benefits.jsx";
import IngredientsAndServing from "../components/IngredientsAndServing.jsx";
import Faq from "../components/Faq.jsx";
import Reviews from "../components/Reviews.jsx";
import { averageRating } from "../utils/format.js";

// ONE reusable page. It gets a product (read from a JSON file) and shows it.
// It contains NO product-specific text: every name, price, benefit, FAQ... comes from `product`.
export default function ProductPage({ product, offer, now }) {
  const [cartMessage, setCartMessage] = useState("");
  const average = averageRating(product.reviews);

  // Colours come from product.theme in the JSON, so each product can have its own accent.
  const themeStyle = {
    "--accent": product.theme.accent,
    "--accent-soft": product.theme.accentSoft,
  };

  return (
    <article className="product-page" style={themeStyle}>
      <div className="hero">
        <Gallery images={product.images} productId={product.id} />
        <div className="hero-details">
          <p className="pack-size">{product.packSize}</p>
          <h1>{product.name}</h1>
          <p className="tagline">{product.tagline}</p>
          <p className="rating-line">
            <Stars rating={average} /> {average} ({product.reviews.length} sample reviews)
          </p>
          <PriceBlock product={product} offer={offer} now={now} />
          <p className="description">{product.shortDescription}</p>
          <button
            type="button"
            className="buy-button"
            onClick={() => setCartMessage("Demo page only: no store is connected yet.")}
          >
            Add to cart
          </button>
          <p className="cart-message" role="status">
            {cartMessage}
          </p>
        </div>
      </div>

      <Benefits benefits={product.benefits} />
      <IngredientsAndServing
        ingredients={product.ingredients}
        ingredientsNote={product.ingredientsNote}
        howToServe={product.howToServe}
      />
      <Faq faqs={product.faqs} />
      <Reviews reviews={product.reviews} disclaimer={product.reviewsDisclaimer} />
    </article>
  );
}
