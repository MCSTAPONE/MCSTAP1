import Head from "next/head";
import { useState, useEffect } from "react";
export default function Page() {
  const [coverage, setCoverage] = useState<any>(null);
  useEffect(() => {
    fetch("/coverage/summary")
      .then((r) => {
        if (!r.ok) throw new Error();
        return r.json();
      })
      .then(setCoverage)
      .catch(() => setCoverage(false));
  }, []);
  return (
    <>
      <Head>
        <title>Coverage Dashboard</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">Coverage Dashboard</div>
      <a href="/dashboard" className="back-btn">
        ← Dashboard
      </a>
      <div id="coverage-content">
        {coverage === null ? (
          "Loading Coverage..."
        ) : !coverage ? (
          "Failed to load dashboard."
        ) : (
          <>
            <div className="summary-container">
              {[
                ["Business Processes", coverage.total_processes],
                ["Total Process Steps", coverage.total_steps],
                ["Automation Maturity", coverage.automation_maturity + "%"],
                ["SAP Modules", coverage.modules.length],
              ].map(([label, value]) => (
                <div key={label} className="summary-card">
                  <div className="summary-title">{label}</div>
                  <div className="summary-value">
                    {typeof value === "object" ? JSON.stringify(value) : value}
                  </div>
                </div>
              ))}
            </div>
            <div className="module-container">
              <h2>Coverage Intelligence</h2>
              {coverage.modules.map((entry: any) => (
                <div key={entry.module} style={{ marginBottom: 15 }}>
                  <div
                    style={{ display: "flex", justifyContent: "space-between" }}
                  >
                    <span>{entry.module}</span>
                    <span>{entry.processes} Processes</span>
                  </div>
                  <div style={{ background: "#ddd", borderRadius: 5 }}>
                    <div
                      style={{
                        width: entry.coverage + "%",
                        background: "#1e88e5",
                        height: 18,
                        borderRadius: 5,
                      }}
                    />
                  </div>
                </div>
              ))}
            </div>
          </>
        )}
      </div>
    </>
  );
}
