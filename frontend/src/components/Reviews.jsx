import Stars from "./Stars.jsx";
import { averageRating } from "../utils/format.js";

export default function Reviews({ reviews, disclaimer }) {
  const average = averageRating(reviews);
  return (
    <section className="section" aria-labelledby="reviews-title">
      <h2 id="reviews-title">Reviews</h2>
      <p className="reviews-summary">
        <Stars rating={average} /> <strong>{average}</strong> from {reviews.length} sample reviews
      </p>
      {disclaimer && <p className="note">{disclaimer}</p>}
      <ul className="reviews">
        {reviews.map((review) => (
          <li key={`${review.name}-${review.date}`}>
            <Stars rating={review.rating} />
            <h3>{review.title}</h3>
            <p>{review.text}</p>
            <p className="reviewer">
              {review.name}, {review.city}
            </p>
          </li>
        ))}
      </ul>
    </section>
  );
}
