import { useState } from "react";
import { isOfferActive } from "../utils/offer.js";

// Shows the offer from config/offer.json, but ONLY while the offer is enabled
// and today's date is inside the configured start/end dates. Otherwise renders nothing.
export default function OfferBanner({ offer, now }) {
  const [copied, setCopied] = useState(false);

  if (!isOfferActive(offer, now)) return null;

  async function copyCode() {
    try {
      await navigator.clipboard.writeText(offer.code);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch {
      // Clipboard can be blocked by the browser; the code is still visible on screen.
    }
  }

  return (
    <aside className="offer-banner" aria-label="Current offer">
      <p className="offer-text">
        <strong>{offer.title}.</strong> {offer.description}
      </p>
      <button type="button" className="offer-code" onClick={copyCode}>
        {copied ? "Copied" : `Copy code ${offer.code}`}
      </button>
    </aside>
  );
}
