import { useState } from "react";
import UploadSection from "./components/UploadSection";
import ResultsPanel from "./components/ResultsPanel";

function App() {
  const [results, setResults] = useState(null);

  return (
    <div className="app">
      <h1>AuditFlow</h1>

      <UploadSection setResults={setResults} />

      {results && <ResultsPanel results={results} />}
    </div>
  );
}

export default App;
