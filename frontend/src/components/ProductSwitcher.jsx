// Tabs that let you switch between products. The labels come from each product's JSON.
export default function ProductSwitcher({ products, selectedId, onSelect }) {
  return (
    <nav className="switcher" aria-label="Choose a product">
      {products.map((product) => (
        <button
          key={product.id}
          type="button"
          className={product.id === selectedId ? "switcher-tab is-active" : "switcher-tab"}
          aria-current={product.id === selectedId ? "page" : undefined}
          onClick={() => onSelect(product.id)}
        >
          {product.name.replace("Daily Brew ", "")}
        </button>
      ))}
    </nav>
  );
}
