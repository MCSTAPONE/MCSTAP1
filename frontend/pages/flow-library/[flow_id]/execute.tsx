import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../../../lib/pageData";
export const getServerSideProps = pageData("/flow-library/{flow_id}/execute");
export default function Page({ data, errorMessage }: PageProps) {
  const { flow, logs } = data;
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
        <title>Flow Execution</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">
        <h1>Flow Execution Result</h1>
      </div>
      <div className="container">
        <a href={"/flow-library/" + flow?.[0]} className="back-btn">
          ← Back to Flow
        </a>
        <br />
        <br />
        <div className="card">
          <h2>{flow?.[1]}</h2>
          <p>
            <strong>Status:</strong>
            <span className="status-success">✅ Execution Completed</span>
          </p>
        </div>
        <br />
        <div className="card">
          <h2>Execution Log</h2>
          {logs?.length ? (
            <>
              {(logs ?? []).length
                ? (logs ?? []).map((log: any, index: number) => (
                    <Fragment key={index}>
                      <div className="log-entry">
                        {typeof log === "object" ? JSON.stringify(log) : log}
                      </div>
                    </Fragment>
                  ))
                : null}
            </>
          ) : (
            <>
              <p>No steps found for this flow.</p>
            </>
          )}
        </div>
      </div>
    </>
  );
}
