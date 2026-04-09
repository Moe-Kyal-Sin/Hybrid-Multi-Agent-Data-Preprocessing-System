function ExecutedSteps({ steps }) {
  if (!steps) return null;

  return (
    <div className="section-card">
      <h2>Executed Steps</h2>

      {steps.length === 0 ? (
        <p>No preprocessing actions were executed.</p>
      ) : (
        <ul className="plan-list">
          {steps.map((step, index) => (
            <li key={`${step}-${index}`}>{step}</li>
          ))}
        </ul>
      )}
    </div>
  );
}

export default ExecutedSteps;