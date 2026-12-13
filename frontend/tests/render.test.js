// Render tests: draw the real React app to HTML (server-side) and check the output.
// This proves both products render from JSON and that the banner obeys the dates.
import { test, before, after } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { createServer } from "vite";
import react from "@vitejs/plugin-react";
import React from "react";
import { renderToString } from "react-dom/server";

let server, App, OfferBanner, offerConfig, products;

before(async () => {
  server = await createServer({
    plugins: [react()],
    server: { middlewareMode: true, fs: { allow: [".."] } },
    appType: "custom",
    logLevel: "error",
  });
  App = (await server.ssrLoadModule("/src/App.jsx")).default;
  OfferBanner = (await server.ssrLoadModule("/src/components/OfferBanner.jsx")).default;
  const content = await server.ssrLoadModule("/src/data/content.js");
  offerConfig = content.offer;
  products = content.products;
});
after(async () => server.close());

// React inserts <!-- --> between adjacent text pieces when rendering to a string; remove them for matching.
const render = (props) => renderToString(React.createElement(App, props)).replaceAll("<!-- -->", "");
const insideOffer = new Date("2026-12-13T12:00:00+05:30");
const beforeOffer = new Date("2026-11-30T12:00:00+05:30");
const afterOffer = new Date("2027-01-02T12:00:00+05:30");

test("at least two products are loaded from /products/*.json", () => {
  assert.ok(products.length >= 2);
});

test("every product renders all required sections from its JSON", () => {
  for (const product of products) {
    const html = render({ now: insideOffer, initialProductId: product.id });
    assert.ok(html.includes(product.name), `${product.id}: name`);
    assert.ok(html.includes(product.packSize), `${product.id}: pack size`);
    for (const b of product.benefits) assert.ok(html.includes(b.title), `${product.id}: benefit ${b.title}`);
    for (const i of product.ingredients) assert.ok(html.includes(i), `${product.id}: ingredient ${i}`);
    for (const s of product.howToServe) assert.ok(html.includes(s), `${product.id}: serve step`);
    assert.equal(product.faqs.length, 4);
    for (const f of product.faqs) assert.ok(html.includes(f.q), `${product.id}: faq`);
    for (const r of product.reviews) assert.ok(html.includes(r.title), `${product.id}: review`);
    assert.ok(html.includes("not real customer testimonials"), `${product.id}: disclaimer`);
  }
});

test("prices: Classic shows ₹540, MRP ₹600 and 10% off", () => {
  const html = render({ now: insideOffer, initialProductId: "classic-cold-brew" });
  assert.ok(html.includes("₹540"));
  assert.ok(html.includes("₹600"));
  assert.ok(html.includes("10% off"));
});

test("products are different pages (switching changes the content)", () => {
  const a = render({ now: insideOffer, initialProductId: "classic-cold-brew" });
  const b = render({ now: insideOffer, initialProductId: "hazelnut-cold-brew" });
  assert.ok(a.includes("Classic Cold Brew") && !a.includes("Hazelnut Cold Brew</h1>"));
  assert.ok(b.includes("Hazelnut Cold Brew</h1>") && b.includes("natural hazelnut flavour"));
});

test("banner is shown inside the date range", () => {
  const html = render({ now: insideOffer });
  assert.ok(html.includes("offer-banner"));
  assert.ok(html.includes(offerConfig.code));
});

test("banner is hidden before the start date and after the end date", () => {
  assert.ok(!render({ now: beforeOffer }).includes("offer-banner"));
  assert.ok(!render({ now: afterOffer }).includes("offer-banner"));
});

test("banner is hidden when disabled in config", () => {
  const html = renderToString(
    React.createElement(OfferBanner, { offer: { ...offerConfig, enabled: false }, now: insideOffer })
  );
  assert.equal(html, "");
});

test("offer price appears only while the offer is live", () => {
  assert.ok(render({ now: insideOffer, initialProductId: "classic-cold-brew" }).includes("₹459"));
  assert.ok(!render({ now: afterOffer, initialProductId: "classic-cold-brew" }).includes("₹459"));
});

test("no product content or offer dates are hardcoded in components/pages", () => {
  const banned = ["Cold Brew", "Hazelnut", "₹", "BREW15", "2026-12", "Arabica", "caffeine"];
  const dirs = ["src/components", "src/pages"];
  for (const dir of dirs) {
    for (const file of fs.readdirSync(dir)) {
      const text = fs.readFileSync(path.join(dir, file), "utf-8");
      for (const word of banned) assert.ok(!text.includes(word), `${dir}/${file} contains "${word}"`);
    }
  }
});
