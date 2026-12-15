import Head from "next/head";

export default function Page() {
  return (
    <>
      <Head>
        <title>Script Studio</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">Script Studio</div>
      <a href="/dashboard" className="back-btn">
        ← Dashboard
      </a>
      <div className="section">
        <h2>Automation Templates</h2>
        <div className="tiles">
          <a href="/script-studio/login" className="tile-link">
            <div className="tile">
              <div className="tile-title">Login</div>
              <div className="tile-desc">SAP Login Template</div>
            </div>
          </a>
          <a href="/script-studio/transaction" className="tile-link">
            <div className="tile">
              <div className="tile-title">Start Transaction</div>
              <div className="tile-desc">Launch SAP Transaction</div>
            </div>
          </a>
          <a href="/script-studio/logout" className="tile-link">
            <div className="tile">
              <div className="tile-title">Logout</div>
              <div className="tile-desc">Exit SAP Session</div>
            </div>
          </a>
        </div>
      </div>
      <div className="section">
        <h2>Script Builder</h2>
        <div className="tiles">
          <a href="/script-studio/builder" className="tile-link">
            <div className="tile">
              <div className="tile-title">Create Script</div>
              <div className="tile-desc">Build Automation Script</div>
            </div>
          </a>
          <a href="/script-studio/recorder" className="tile-link">
            <div className="tile">
              <div className="tile-title">SAP Recorder</div>
              <div className="tile-desc">Capture SAP Actions</div>
            </div>
          </a>
          <a href="/script-studio/library" className="tile-link">
            <div className="tile">
              <div className="tile-title">Script Library</div>
              <div className="tile-desc">Manage Generated Scripts</div>
            </div>
          </a>
        </div>
      </div>
    </>
  );
}
