import { useState } from "react";

function FileUpload({ onUpload }) {
  const [selectedFile, setSelectedFile] = useState(null);
  const [error, setError] = useState("");
  const [isUploading, setIsUploading] = useState(false);

  const handleFileChange = (event) => {
    const file = event.target.files?.[0] || null;

    if (!file) {
      setSelectedFile(null);
      return;
    }

    if (!file.name.toLowerCase().endsWith(".csv")) {
      setError("Please select a CSV file.");
      setSelectedFile(null);
      return;
    }

    setError("");
    setSelectedFile(file);
  };

  const handleUpload = async () => {
    if (!selectedFile) {
      setError("Please choose a CSV file before uploading.");
      return;
    }

    try {
      setError("");
      setIsUploading(true);

      if (onUpload) {
        await onUpload(selectedFile);
      }
    } catch (err) {
      setError(err.message || "Upload failed.");
    } finally {
      setIsUploading(false);
    }
  };

  return (
    <div className="section-card">
      <h2>Upload CSV</h2>

      <input type="file" accept=".csv" onChange={handleFileChange} />

      {selectedFile && (
        <p className="info-text">Selected file: {selectedFile.name}</p>
      )}

      {error && <p className="error-text">{error}</p>}

      <button onClick={handleUpload} disabled={isUploading}>
        {isUploading ? "Uploading..." : "Upload File"}
      </button>
    </div>
  );
}

export default FileUpload;