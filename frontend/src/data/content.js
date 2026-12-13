// The ONLY place where content files are loaded.
// - Every file in /products/*.json becomes a product automatically.
//   To add a new product: drop a new JSON file in /products. No React changes needed.
// - /config/offer.json controls the offer banner.
import offer from "../../../config/offer.json";

const productModules = import.meta.glob("../../../products/*.json", {
  eager: true,
  import: "default",
});

export const products = Object.values(productModules).sort((a, b) =>
  a.id.localeCompare(b.id)
);

export { offer };
