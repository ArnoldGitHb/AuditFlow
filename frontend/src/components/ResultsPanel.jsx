function ResultsPanel({ results }) {

  return (
    <div className="results-panel">

      <h2>Analysis Results</h2>

      <p>
        <strong>File:</strong> {results.filename}
      </p>

      <h3>Detected Bold Totals</h3>

      {results.bold_totals.map((item, index) => (
        <div key={index} className="card">
          <p>Value: {item.value}</p>
          <p>Page: {item.page}</p>
        </div>
      ))}

      <h3>Reconciliation Results</h3>

      {results.results.map((result, index) => (
        <div key={index} className="card">
          <p>
            Expected: {result.expected_total}
          </p>
           
  

          <p>
            Calculated: {result.calculated_total}
          </p>

          <p>
            Difference: {result.difference}
          </p>

          <p>
            Status:
            <span
              className={
                result.status === "MATCH"
                  ? "match"
                  : "mismatch"
              }
            >
              {" "}
              {result.status}
            </span>
          </p>
        </div>
      ))}
       
      <a
             href="https://fluffy-space-happiness-7vw47w6rvp742v54-8000.app.github.dev/reports/reviewed.pdf"
                 download
              >
             Download Reviewed PDF
            </a>

    </div>
  );
}

export default ResultsPanel;