import Head from "next/head";

export default function Page() {
  return (
    <>
      <Head>
        <title>Risk Assessment Dashboard</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">Risk Assessment Dashboard</div>
      <a href="/dashboard" className="back-btn">
        ← Dashboard
      </a>
      <div className="summary-container">
        <div className="summary-card">
          <div className="summary-title">Overall Risk Score</div>
          <div className="summary-value">62</div>
        </div>
        <div className="summary-card">
          <div className="summary-title">High Risk</div>
          <div className="summary-value">2</div>
        </div>
        <div className="summary-card">
          <div className="summary-title">Medium Risk</div>
          <div className="summary-value">2</div>
        </div>
        <div className="summary-card">
          <div className="summary-title">Low Risk</div>
          <div className="summary-value">2</div>
        </div>
      </div>
      <div className="module-container">
        <h2>Risk Matrix</h2>
        <div className="risk-item green">🟢 PM - Low Risk</div>
        <div className="risk-item green">🟢 CO - Low Risk</div>
        <div className="risk-item orange">🟡 MM - Medium Risk</div>
        <div className="risk-item orange">🟡 FI - Medium Risk</div>
        <div className="risk-item red">🔴 SD - High Risk</div>
        <div className="risk-item red">🔴 WM - High Risk</div>
        <div className="risk-item red">🔴 TR - High Risk</div>
        <div className="risk-item red">🔴 LO - High Risk</div>
        <div className="risk-item red">🔴 PP - High Risk</div>
        <div className="risk-item red">🔴 PLM - High Risk</div>
        <div className="risk-item red">🔴 QM - High Risk</div>
        <div className="risk-item red">🔴 SCM - High Risk</div>
        <div className="risk-item red">🔴 PROC - High Risk</div>
      </div>
      <div className="module-container">
        <h2>Management Recommendations</h2>
        <ul>
          <li>Increase SCM automation coverage</li>
          <li>Increase PROC automation coverage</li>
          <li>Increase QM automation coverage</li>
          <li>Increase PLM automation coverage</li>
          <li>Increase PP automation coverage</li>
          <li>Increase LO automation coverage</li>
          <li>Increase TR automation coverage</li>
          <li>Increase SD automation coverage</li>
          <li>Increase WM test execution frequency</li>
          <li>Review FI regression scope</li>
          <li>Maintain PM and CO coverage levels</li>
        </ul>
      </div>
    </>
  );
}
