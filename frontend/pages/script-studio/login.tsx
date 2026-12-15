import Head from "next/head";

export default function Page() {
  return (
    <>
      <Head>
        <title>Login Template</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">Login Template</div>
      <a href="/script-studio" className="back-btn">
        ← Script Studio
      </a>
      <div className="table-container">
        <h2>Template Information</h2>
        <p>
          <b>Name:</b> SAP Login
        </p>
        <p>
          <b>Purpose:</b> Connect and login to SAP
        </p>
        <p>
          <b>Source:</b> sap_client.py + sap_login.py
        </p>
        <p>
          <b>Inputs:</b>
        </p>
        <ul>
          <li>SAP_USER</li>
          <li>SAP_PASS</li>
          <li>SAP_LANG</li>
        </ul>
        <p>
          <b>Output:</b> Active SAP Session
        </p>
      </div>
    </>
  );
}
