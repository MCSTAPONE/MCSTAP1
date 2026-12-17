"use client";
import { useState } from "react";

export default function Page() {
  const [status, setStatus] = useState("");
  async function run() {
    setStatus("Running PM Flow...");
    try {
      const response = await fetch("/pm/run", { method: "POST" });
      if (!response.ok) throw new Error();
      const data = await response.json();
      setStatus(
        data.status === "SUCCESS" && data.return_code === 0
          ? "SUCCESS"
          : "FAILED",
      );
    } catch {
      setStatus(
        "Unable to confirm the result. Check execution history before retrying.",
      );
    }
  }
  return (
    <>
      <div className="header">PM Execution Center</div>

      <a href="/pm" className="back-btn">
        ← Back to PM
      </a>

      <div className="section">
        <h2>Business Process Execution</h2>

        <div className="tile">
          <div className="tile-title">PM Lifecycle</div>

          <div className="tile-desc">
            IW31 → IW32 → IW33 → IW39 → IW40 → IW41 → IW23 → ME51N
          </div>

          <br />

          <button
            id="runButton"
            onClick={run}
            disabled={status === "Running PM Flow..."}
            className="back-btn"
          >
            Run PM Flow
          </button>
        </div>

        <br />

        <div id="result" role="status">
          {status && (
            <div className="result-card">
              <h2>Execution Results</h2>
              <span className={status === "SUCCESS" ? "success" : "failed"}>
                {status}
              </span>
              {status === "SUCCESS" && (
                <div className="result-list">
                  {[
                    "IW31 Create Order",
                    "IW32 Change Order",
                    "IW33 Display Order",
                    "IW39 Display Orders",
                    "IW40 Processing",
                    "IW41 Confirmation",
                    "IW23 Notification",
                    "ME51N Purchase Requisition",
                  ].map((step) => (
                    <div key={step}>{step}</div>
                  ))}
                </div>
              )}
            </div>
          )}
        </div>
      </div>
    </>
  );
}
