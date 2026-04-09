function ProfileTable({ profile }) {
  if (!profile) return null;

  return (
    <div className="section-card">
      <h2>Dataset Profile</h2>

      <div className="table-wrapper">
        <table>
          <thead>
            <tr>
              <th>Column</th>
              <th>Type</th>
              <th>Missing Count</th>
              <th>Missing %</th>
              <th>Unique Count</th>
            </tr>
          </thead>
          <tbody>
            {profile.column_profiles.map((column) => (
              <tr key={column.name}>
                <td>{column.name}</td>
                <td>{column.detected_type}</td>
                <td>{column.missing_count}</td>
                <td>{column.missing_percent}</td>
                <td>{column.unique_count}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export default ProfileTable;