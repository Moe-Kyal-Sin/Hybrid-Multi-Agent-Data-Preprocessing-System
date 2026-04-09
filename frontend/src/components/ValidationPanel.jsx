function ValidationPanel({ validation }) {
  if (!validation) return null;

  return (
    <div className="section-card">
      <h2>Validation</h2>

      <p>
        <strong>Overall Status:</strong>{" "}
        <span className={validation.is_valid ? "valid-text" : "invalid-text"}>
          {validation.is_valid ? "Valid" : "Invalid"}
        </span>
      </p>

      <div className="table-wrapper">
        <table>
          <thead>
            <tr>
              <th>Check Name</th>
              <th>Passed</th>
              <th>Details</th>
            </tr>
          </thead>
          <tbody>
            {validation.checks.map((check) => (
              <tr key={check.name}>
                <td>{check.name}</td>
                <td className={check.passed ? "valid-text" : "invalid-text"}>
                  {check.passed ? "Yes" : "No"}
                </td>
                <td>{check.details}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {validation.warnings && validation.warnings.length > 0 && (
        <div className="warning-box">
          <h3>Warnings</h3>
          <ul className="plan-list">
            {validation.warnings.map((warning, index) => (
              <li key={`${warning}-${index}`}>{warning}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

export default ValidationPanel;