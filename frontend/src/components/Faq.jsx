// Uses the browser's built-in <details> element: accessible and needs no JavaScript state.
export default function Faq({ faqs }) {
  return (
    <section className="section" aria-labelledby="faq-title">
      <h2 id="faq-title">Questions, answered</h2>
      <div className="faq-list">
        {faqs.map((faq) => (
          <details key={faq.q}>
            <summary>{faq.q}</summary>
            <p>{faq.a}</p>
          </details>
        ))}
      </div>
    </section>
  );
}
