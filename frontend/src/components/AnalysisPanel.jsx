function AnalysisPanel({ analysis }) {
  if (!analysis) return null;

  return (
    <div className="section-card">
      <h2>Analysis Agent</h2>

      <p><strong>Summary:</strong> {analysis.summary}</p>

      <div className="analysis-grid">
        <div className="analysis-box">
          <h3>Numeric Columns</h3>
          {analysis.numeric_columns.length > 0 ? (
            <ul className="simple-list">
              {analysis.numeric_columns.map((column) => (
                <li key={column}>{column}</li>
              ))}
            </ul>
          ) : (
            <p>None</p>
          )}
        </div>

        <div className="analysis-box">
          <h3>Categorical Columns</h3>
          {analysis.categorical_columns.length > 0 ? (
            <ul className="simple-list">
              {analysis.categorical_columns.map((column) => (
                <li key={column}>{column}</li>
              ))}
            </ul>
          ) : (
            <p>None</p>
          )}
        </div>

        <div className="analysis-box">
          <h3>Columns with Missing Values</h3>
          {analysis.columns_with_missing_values.length > 0 ? (
            <ul className="simple-list">
              {analysis.columns_with_missing_values.map((column) => (
                <li key={column}>{column}</li>
              ))}
            </ul>
          ) : (
            <p>None</p>
          )}
        </div>

        <div className="analysis-box">
          <h3>Duplicate Rows</h3>
          <p>{analysis.duplicate_rows}</p>
        </div>
      </div>

      <h3>Detected Issues</h3>
      {analysis.detected_issues.length > 0 ? (
        <div className="table-wrapper">
          <table>
            <thead>
              <tr>
                <th>Issue Type</th>
                <th>Column</th>
                <th>Severity</th>
                <th>Description</th>
              </tr>
            </thead>
            <tbody>
              {analysis.detected_issues.map((issue, index) => (
                <tr key={`${issue.issue_type}-${issue.column || "none"}-${index}`}>
                  <td>{issue.issue_type}</td>
                  <td>{issue.column || "—"}</td>
                  <td>{issue.severity}</td>
                  <td>{issue.description}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      ) : (
        <p>No issues detected.</p>
      )}
    </div>
  );
}

export default AnalysisPanel;