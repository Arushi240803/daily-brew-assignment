export default function Benefits({ benefits }) {
  return (
    <section className="section" aria-labelledby="benefits-title">
      <h2 id="benefits-title">Why you will like it</h2>
      <ul className="benefits">
        {benefits.map((benefit) => (
          <li key={benefit.title}>
            <h3>{benefit.title}</h3>
            <p>{benefit.text}</p>
          </li>
        ))}
      </ul>
    </section>
  );
}
