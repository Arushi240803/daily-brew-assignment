// Pure helper functions for the offer banner.
// They take plain values (no React, no clock) so they are easy to test.

// Returns true only if the offer is enabled AND "now" is between startDate and endDate.
// If the dates in the config are broken, we hide the banner (safe default).
export function isOfferActive(offer, now = new Date()) {
  if (!offer || offer.enabled !== true) return false;
  const start = new Date(offer.startDate);
  const end = new Date(offer.endDate);
  if (Number.isNaN(start.getTime()) || Number.isNaN(end.getTime())) return false;
  return now.getTime() >= start.getTime() && now.getTime() <= end.getTime();
}

// Price after a percentage discount, rounded to the nearest rupee.
export function priceAfterPercent(price, percent) {
  return Math.round(price * (1 - percent / 100));
}

// For testing only: while running "npm run dev" you can open
//   http://localhost:5173/?now=2027-01-05
// to pretend today is that date. This is ignored in the production build.
export function getTestNowFromUrl(search, isDev) {
  if (!isDev) return null;
  const value = new URLSearchParams(search).get("now");
  if (!value) return null;
  const date = new Date(value);
  return Number.isNaN(date.getTime()) ? null : date;
}
