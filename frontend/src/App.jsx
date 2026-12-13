import { useEffect, useState } from "react";
import { products, offer } from "./data/content.js";
import OfferBanner from "./components/OfferBanner.jsx";
import ProductSwitcher from "./components/ProductSwitcher.jsx";
import ProductPage from "./pages/ProductPage.jsx";
import { useNow } from "./utils/useNow.js";
import { getTestNowFromUrl } from "./utils/offer.js";

// The URL hash (#hazelnut-cold-brew) remembers which product is open,
// so the browser back button and shared links work.
function productIdFromHash() {
  if (typeof window === "undefined") return null;
  return window.location.hash.replace("#", "");
}

// `now` and `initialProductId` are optional and mainly used by tests.
export default function App({ now: nowOverride, initialProductId }) {
  const testNow =
    nowOverride ??
    (typeof window === "undefined"
      ? null
      : getTestNowFromUrl(window.location.search, import.meta.env.DEV));
  const now = useNow(testNow);

  const [selectedId, setSelectedId] = useState(() => {
    const wanted = initialProductId ?? productIdFromHash();
    return products.some((p) => p.id === wanted) ? wanted : products[0].id;
  });

  useEffect(() => {
    function onHashChange() {
      const wanted = productIdFromHash();
      if (products.some((p) => p.id === wanted)) setSelectedId(wanted);
    }
    window.addEventListener("hashchange", onHashChange);
    return () => window.removeEventListener("hashchange", onHashChange);
  }, []);

  function selectProduct(id) {
    setSelectedId(id);
    window.location.hash = id;
  }

  const product = products.find((p) => p.id === selectedId);

  return (
    <>
      <OfferBanner offer={offer} now={now} />
      <header className="site-header">
        <span className="brand">Daily Brew</span>
        <ProductSwitcher products={products} selectedId={selectedId} onSelect={selectProduct} />
      </header>
      <main>
        <ProductPage product={product} offer={offer} now={now} />
      </main>
      <footer className="site-footer">
        <p>Daily Brew is a fictional brand created for a coding assignment.</p>
      </footer>
    </>
  );
}
