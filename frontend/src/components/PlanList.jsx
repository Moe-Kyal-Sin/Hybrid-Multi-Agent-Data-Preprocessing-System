function formatPlanStep(step) {
  if (step.column && step.method) {
    return `${step.action} → column: ${step.column}, method: ${step.method}`;
  }

  if (step.column) {
    return `${step.action} → column: ${step.column}`;
  }

  return step.action;
}

function PlanList({ plan }) {
  if (!plan) return null;

  return (
    <div className="section-card">
      <h2>Preprocessing Plan</h2>

      {plan.steps.length === 0 ? (
        <p>No preprocessing steps were generated.</p>
      ) : (
        <ul className="plan-list">
          {plan.steps.map((step, index) => (
            <li key={`${step.action}-${step.column || "none"}-${index}`}>
              {formatPlanStep(step)}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

export default PlanList;