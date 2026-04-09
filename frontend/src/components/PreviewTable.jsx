function PreviewTable({ title, rows }) {
  if (!rows || rows.length === 0) {
    return (
      <div className="section-card">
        <h2>{title}</h2>
        <p>No preview data available.</p>
      </div>
    );
  }

  const columns = Object.keys(rows[0]);

  return (
    <div className="section-card">
      <h2>{title}</h2>

      <div className="table-wrapper">
        <table>
          <thead>
            <tr>
              {columns.map((column) => (
                <th key={column}>{column}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {rows.map((row, rowIndex) => (
              <tr key={rowIndex}>
                {columns.map((column) => (
                  <td key={`${rowIndex}-${column}`}>
                    {row[column] === "" ? "—" : String(row[column])}
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export default PreviewTable;