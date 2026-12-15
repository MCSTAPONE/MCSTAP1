import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../../../lib/pageData";
export const getServerSideProps = pageData(
  "/test-cases/{test_case_id}/execute-result",
);
export default function Page({ data, errorMessage }: PageProps) {
  const { execution } = data;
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
        <title>Execution Result | MC STAP</title>
        <link rel="stylesheet" href="/static/css/test_execution_result.css" />
      </Head>
      <div
        className="page-header"
        style={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          marginBottom: "25px",
        }}
      >
        <h1
          className="page-title"
          style={{ fontSize: "28px", fontWeight: "bold", margin: "0" }}
        >
          Execution Result
        </h1>
        <a
          href="/test-cases"
          style={{
            display: "inline-flex",
            alignItems: "center",
            textDecoration: "none",
            backgroundColor: "#1f2937",
            color: "#ffffff",
            padding: "10px 18px",
            borderRadius: "6px",
            fontSize: "14px",
            fontWeight: "600",
          }}
        >
          ← Back to Test Cases
        </a>
      </div>
      <div className="card">
        <h2>Summary</h2>
        <p>
          <strong>Execution Evidence ID:</strong>
          {execution?.execution_id}
        </p>
        <p>
          <strong>Test Case Database ID:</strong>
          {execution?.test_case_id}
        </p>
        <p>
          <strong>Overall Status:</strong>
          {execution?.status == "SUCCESS" ? (
            <>
              <span className="status-success">✅ SUCCESS</span>
            </>
          ) : (
            <>
              <span className="status-failed">❌ {execution?.status}</span>
            </>
          )}
        </p>
      </div>
      <div className="card">
        <h2>Execution Target</h2>
        {Object.keys(execution?.system_data ?? {}).length ? (
          <>
            <div className="system-grid">
              <div className="system-item">
                <div className="system-label">SDC Name</div>
                <div className="system-value">
                  {execution?.system_data?.sdc_name}
                </div>
              </div>
              <div className="system-item">
                <div className="system-label">Environment</div>
                <div className="system-value">
                  {execution?.system_data?.environment}
                </div>
              </div>
              <div className="system-item">
                <div className="system-label">SAP Logon Entry</div>
                <div className="system-value">
                  {execution?.system_data?.sap_logon_entry}
                </div>
              </div>
              <div className="system-item">
                <div className="system-label">SAP System ID</div>
                <div className="system-value">
                  {execution?.system_data?.sap_system_id || "-"}
                </div>
              </div>
              <div className="system-item">
                <div className="system-label">Client</div>
                <div className="system-value">
                  {execution?.system_data?.client}
                </div>
              </div>
              <div className="system-item">
                <div className="system-label">Language</div>
                <div className="system-value">
                  {execution?.system_data?.language}
                </div>
              </div>
            </div>
          </>
        ) : (
          <>
            <p>No SDC execution target was provided.</p>
          </>
        )}
      </div>
      <div className="card">
        <h2>Asset Execution Results</h2>
        <table>
          <thead>
            <tr>
              <th>Asset</th>
              <th>Status</th>
              <th>Details</th>
            </tr>
          </thead>
          <tbody>
            {(execution?.results ?? []).length
              ? (execution?.results ?? []).map((item: any, index: number) => (
                  <Fragment key={index}>
                    <tr>
                      <td>{item?.asset}</td>
                      <td>
                        <span className="asset-success">✅ Completed</span>
                      </td>
                      <td>
                        <div className="json-box">{item?.status}</div>
                      </td>
                    </tr>
                  </Fragment>
                ))
              : null}
          </tbody>
        </table>
      </div>
      <div className="card">
        <h2>Runtime Context</h2>
        {Object.keys(execution?.runtime ?? {}).length ? (
          <>
            <div className="runtime-box">
              {(Object.entries(execution?.runtime ?? {}) ?? []).length
                ? (Object.entries(execution?.runtime ?? {}) ?? []).map(
                    ([key, value]: any, index: number) => (
                      <Fragment key={index}>
                        <div>
                          {key} ={" "}
                          {typeof value === "object"
                            ? JSON.stringify(value)
                            : value}
                        </div>
                      </Fragment>
                    ),
                  )
                : null}
            </div>
          </>
        ) : (
          <>
            <p>No runtime context was produced.</p>
          </>
        )}
      </div>
    </>
  );
}
