import { useState } from "react";
import AnalysisPanel from "../components/AnalysisPanel";
import ExecutedSteps from "../components/ExecutedSteps";
import FileUpload from "../components/FileUpload";
import PlanValidationPanel from "../components/PlanValidationPanel";
import PlanningPanel from "../components/PlanningPanel";
import PreviewTable from "../components/PreviewTable";
import ProfileTable from "../components/ProfileTable";
import ReportBox from "../components/ReportBox";
import SummaryCard from "../components/SummaryCard";
import ValidationPanel from "../components/ValidationPanel";
import { uploadCsv } from "../services/api";

function Home() {
  const [result, setResult] = useState(null);
  const [apiError, setApiError] = useState("");

  const handleUpload = async (file) => {
    setApiError("");
    setResult(null);

    try {
      const data = await uploadCsv(file);
      setResult(data);
    } catch (error) {
      setApiError(error.message || "Something went wrong.");
    }
  };

  return (
    <div className="app-container">
      <div className="page-card">
        <h1>Multi-Agent LLM Preprocessing System</h1>
        <p>Upload a CSV file to start preprocessing.</p>

        <FileUpload onUpload={handleUpload} />

        {apiError && (
          <div className="section-card">
            <h2>Error</h2>
            <p className="error-text">{apiError}</p>
          </div>
        )}

        {result && (
          <>
            <SummaryCard result={result} />
            <ProfileTable profile={result.profile} />
            <AnalysisPanel analysis={result.analysis} />
            <PlanningPanel planning={result.planning} />
            <PlanValidationPanel planValidation={result.plan_validation} />
            <PreviewTable
              title="Original Data Preview"
              rows={result.original_preview}
            />
            <PreviewTable
              title="Processed Data Preview"
              rows={result.processed_preview}
            />
            <ExecutedSteps steps={result.executed_steps} />
            <ValidationPanel validation={result.validation} />
            <ReportBox report={result.report} explanation={result.explanation} />
          </>
        )}
      </div>
    </div>
  );
}

export default Home;