function PlanValidationPanel({ planValidation }) {
  if (!planValidation) return null;

  return (
    <div className="section-card">
      <h2>Plan Validation Agent</h2>

      <p>
        <strong>Approved:</strong>{" "}
        <span className={planValidation.approved ? "valid-text" : "invalid-text"}>
          {planValidation.approved ? "Yes" : "No"}
        </span>
      </p>

      <p><strong>Summary:</strong> {planValidation.summary}</p>

      <h3>Approved Plan</h3>
      {planValidation.approved_plan?.steps?.length > 0 ? (
        <ul className="plan-list">
          {planValidation.approved_plan.steps.map((step, index) => (
            <li key={`${step.action}-${step.column || "none"}-${index}`}>
              <strong>{step.action}</strong>
              {step.column ? ` → column: ${step.column}` : ""}
              {step.method ? `, method: ${step.method}` : ""}
            </li>
          ))}
        </ul>
      ) : (
        <p>No approved steps.</p>
      )}

      {planValidation.warnings && planValidation.warnings.length > 0 && (
        <div className="warning-box">
          <h3>Plan Validation Warnings</h3>
          <ul className="plan-list">
            {planValidation.warnings.map((warning, index) => (
              <li key={`${warning}-${index}`}>{warning}</li>
            ))}
          </ul>
        </div>
      )}

      {planValidation.rejected_reasons && planValidation.rejected_reasons.length > 0 && (
        <div className="error-box">
          <h3>Rejected Reasons</h3>
          <ul className="plan-list">
            {planValidation.rejected_reasons.map((reason, index) => (
              <li key={`${reason}-${index}`}>{reason}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

export default PlanValidationPanel;