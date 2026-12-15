import Head from "next/head";
import { useState } from "react";
export default function Page() {
  const [message, setMessage] = useState("");
  async function connect() {
    setMessage("Checking SAP session...");
    try {
      const result = await fetch("/script-studio/start-recorder").then((r) =>
        r.json(),
      );
      setMessage(
        result.status === "SUCCESS"
          ? "SAP Session Connected. System " + result.system
          : "Connection Failed. " + result.message,
      );
    } catch {
      setMessage("Unable to check the SAP session.");
    }
  }
  return (
    <>
      <Head>
        <title>SAP Recorder</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">SAP Recorder</div>
      <a href="/script-studio" className="back-btn">
        ← Script Studio
      </a>
      <div className="table-container">
        <h2>Recorder</h2>
        <p>
          Future capability to capture SAP GUI actions and automatically
          generate automation steps.
        </p>
        <button id="checkSessionBtn" onClick={connect} className="back-btn">
          Start Recording
        </button>
        <br />
        <br />
        <div id="sessionResult" role="status">
          {message}
        </div>
        <br />
        <br />
        <h3>Status</h3>
        <p>🚧 Coming Soon</p>
      </div>
    </>
  );
}
