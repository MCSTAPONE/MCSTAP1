import Head from "next/head";
export default function Page() {
  return (
    <>
      <Head>
        <title>Logout Template</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">Logout Template</div>
      <a href="/script-studio" className="back-btn">
        Script Studio
      </a>
      <main className="table-container">
        <h2>SAP Logout</h2>
        <p>End a SAP session with the logout step in your automation script.</p>
        <a href="/script-studio/builder" className="back-btn">
          Script Builder
        </a>
      </main>
    </>
  );
}
