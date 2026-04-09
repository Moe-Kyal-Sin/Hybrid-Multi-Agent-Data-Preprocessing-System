function ReportBox({ report, explanation }) {
  if (!report) return null;

  return (
    <div className="section-card">
      <h2>Generated Report</h2>

      {explanation?.summary && (
        <p><strong>Explanation Agent Summary:</strong> {explanation.summary}</p>
      )}

      <pre className="report-box">{report}</pre>
    </div>
  );
}

export default ReportBox;