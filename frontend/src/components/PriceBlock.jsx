import { formatMoney, discountPercent } from "../utils/format.js";
import { isOfferActive, priceAfterPercent } from "../utils/offer.js";

// Selling price, struck-through MRP and "% off".
// While the offer is live, also shows the price after the offer code.
export default function PriceBlock({ product, offer, now }) {
  const off = discountPercent(product.price, product.mrp);
  const showOfferPrice = isOfferActive(offer, now);
  const offerPrice = showOfferPrice ? priceAfterPercent(product.price, offer.discountPercent) : null;

  return (
    <div className="price-block">
      <div className="price-row">
        <span className="price">{formatMoney(product.price, product.currency)}</span>
        <s className="mrp" aria-label={`MRP ${formatMoney(product.mrp, product.currency)}`}>
          {formatMoney(product.mrp, product.currency)}
        </s>
        {off > 0 && <span className="off-tag">{`${off}% off`}</span>}
      </div>
      <p className="tax-note">Inclusive of all taxes</p>
      {showOfferPrice && (
        <p className="offer-price">
          {formatMoney(offerPrice, product.currency)} with code <strong>{offer.code}</strong>
        </p>
      )}
    </div>
  );
}
