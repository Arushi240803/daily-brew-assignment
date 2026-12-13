// Ingredients on one side, "how to serve" steps on the other (stacked on phones).
export default function IngredientsAndServing({ ingredients, ingredientsNote, howToServe }) {
  return (
    <section className="section two-col">
      <div aria-labelledby="ingredients-title" role="region">
        <h2 id="ingredients-title">Ingredients</h2>
        <ul className="ingredient-list">
          {ingredients.map((item) => (
            <li key={item}>{item}</li>
          ))}
        </ul>
        {ingredientsNote && <p className="note">{ingredientsNote}</p>}
      </div>
      <div aria-labelledby="serve-title" role="region">
        <h2 id="serve-title">How to serve</h2>
        <ol className="serve-steps">
          {howToServe.map((step) => (
            <li key={step}>{step}</li>
          ))}
        </ol>
      </div>
    </section>
  );
}
