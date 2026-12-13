// Unit tests for the date logic of the offer banner. Run with: npm test
import { test } from "node:test";
import assert from "node:assert/strict";
import { isOfferActive, priceAfterPercent, getTestNowFromUrl } from "../src/utils/offer.js";

const offer = {
  enabled: true,
  startDate: "2026-12-01T00:00:00+05:30",
  endDate: "2026-12-31T23:59:59+05:30",
};

test("active in the middle of the date range", () => {
  assert.equal(isOfferActive(offer, new Date("2026-12-13T12:00:00+05:30")), true);
});
test("active exactly at start and end", () => {
  assert.equal(isOfferActive(offer, new Date("2026-12-01T00:00:00+05:30")), true);
  assert.equal(isOfferActive(offer, new Date("2026-12-31T23:59:59+05:30")), true);
});
test("hidden one second before start and one second after end", () => {
  assert.equal(isOfferActive(offer, new Date("2026-11-30T23:59:59+05:30")), false);
  assert.equal(isOfferActive(offer, new Date("2027-01-01T00:00:00+05:30")), false);
});
test("hidden when disabled, even inside the dates", () => {
  assert.equal(isOfferActive({ ...offer, enabled: false }, new Date("2026-12-13")), false);
});
test("hidden when config is missing or dates are invalid", () => {
  assert.equal(isOfferActive(null, new Date()), false);
  assert.equal(isOfferActive({ ...offer, startDate: "not a date" }, new Date("2026-12-13")), false);
});
test("price after 15% off", () => {
  assert.equal(priceAfterPercent(540, 15), 459);
  assert.equal(priceAfterPercent(570, 15), 485);
});
test("?now= override works only in dev", () => {
  assert.equal(getTestNowFromUrl("?now=2027-01-05", false), null);
  assert.equal(getTestNowFromUrl("?now=2027-01-05", true).getUTCFullYear(), 2027);
  assert.equal(getTestNowFromUrl("?now=garbage", true), null);
});
