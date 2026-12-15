import Head from "next/head";
export default function Page() {
  return (
    <>
      <Head>
        <title>Transaction Template</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">Transaction Template</div>
      <a href="/script-studio" className="back-btn">
        Script Studio
      </a>
      <main className="table-container">
        <h2>SAP Transaction</h2>
        <p>
          Start a SAP transaction using the transaction code in a
          START_TRANSACTION step.
        </p>
        <a href="/script-studio/builder" className="back-btn">
          Script Builder
        </a>
      </main>
    </>
  );
}
