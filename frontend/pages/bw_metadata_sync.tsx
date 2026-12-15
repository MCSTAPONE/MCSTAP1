import Head from "next/head";

import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/bw_metadata_sync");
export default function Page({ data, errorMessage }: PageProps) {
  const { result } = data;
  if (errorMessage)
    return (
      <main>
        <p role="alert">{errorMessage}</p>
        <a href="/dashboard">Dashboard</a>
      </main>
    );
  return (
    <>
      <Head>
        <title>BW Metadata Sync</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">BW Metadata Sync</div>
      <div className="table-container" style={{ margin: "20px" }}>
        <h2>BW Metadata Sync</h2>
        <form action="/bw_metadata_sync/run" method="post">
          <button type="submit" className="back-btn">
            Sync BW Metadata
          </button>
        </form>
        {result ? (
          <>
            <br />
            <br />
            <div className="card">
              <div
                style={{
                  display: "flex",
                  justifyContent: "space-between",
                  alignItems: "center",
                  marginBottom: "10px",
                }}
              >
                <h3 style={{ margin: "0" }}>Sync Result</h3>
                <div className="header-actions">
                  <a href="/dashboard" className="back-btn">
                    Dashboard
                  </a>
                </div>
              </div>
              <pre>
                Status : {result?.status}
                InfoObjects Found : {result?.infoobjects_found}
                InfoObjects Synced : {result?.infoobjects_synced}
                RSRT Objects Synced: {result?.rsrt_objects_synced}
              </pre>
            </div>
          </>
        ) : null}
      </div>
    </>
  );
}
