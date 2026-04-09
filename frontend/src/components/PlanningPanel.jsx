function PlanningPanel({ planning }) {
  if (!planning) return null;

  return (
    <div className="section-card">
      <h2>Planning Agent</h2>

      <p><strong>Summary:</strong> {planning.summary}</p>

      <h3>Planned Steps</h3>
      {planning.plan?.steps?.length > 0 ? (
        <ul className="plan-list">
          {planning.plan.steps.map((step, index) => (
            <li key={`${step.action}-${step.column || "none"}-${index}`}>
              <strong>{step.action}</strong>
              {step.column ? ` → column: ${step.column}` : ""}
              {step.method ? `, method: ${step.method}` : ""}
            </li>
          ))}
        </ul>
      ) : (
        <p>No steps generated.</p>
      )}

      <h3>Reasoning</h3>
      {planning.reasoning?.length > 0 ? (
        <div className="table-wrapper">
          <table>
            <thead>
              <tr>
                <th>Action</th>
                <th>Column</th>
                <th>Reason</th>
              </tr>
            </thead>
            <tbody>
              {planning.reasoning.map((item, index) => (
                <tr key={`${item.action}-${item.column || "none"}-${index}`}>
                  <td>{item.action}</td>
                  <td>{item.column || "—"}</td>
                  <td>{item.reason}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      ) : (
        <p>No reasoning available.</p>
      )}

      {planning.warnings && planning.warnings.length > 0 && (
        <div className="warning-box">
          <h3>Planning Warnings</h3>
          <ul className="plan-list">
            {planning.warnings.map((warning, index) => (
              <li key={`${warning}-${index}`}>{warning}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

export default PlanningPanel;