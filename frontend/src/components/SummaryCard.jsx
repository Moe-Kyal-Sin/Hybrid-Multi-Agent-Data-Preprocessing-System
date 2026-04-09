function SummaryCard({ result }) {
  if (!result) return null;

  return (
    <div className="section-card">
      <h2>Summary</h2>
      <div className="summary-grid">
        <div className="summary-item">
          <span className="summary-label">Filename</span>
          <span>{result.filename}</span>
        </div>

        <div className="summary-item">
          <span className="summary-label">Original Rows</span>
          <span>{result.profile.rows}</span>
        </div>

        <div className="summary-item">
          <span className="summary-label">Original Columns</span>
          <span>{result.profile.columns}</span>
        </div>

        <div className="summary-item">
          <span className="summary-label">Processed Rows</span>
          <span>{result.processed_rows}</span>
        </div>

        <div className="summary-item">
          <span className="summary-label">Processed Columns</span>
          <span>{result.processed_columns}</span>
        </div>

        <div className="summary-item">
          <span className="summary-label">Duplicate Rows</span>
          <span>{result.profile.duplicate_rows}</span>
        </div>
      </div>

      <p className="success-text">{result.message}</p>
    </div>
  );
}

export default SummaryCard;