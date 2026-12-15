import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../../../lib/pageData";
export const getServerSideProps = pageData(
  "/reports/executions/{execution_id}",
);
export default function Page({ data, errorMessage }: PageProps) {
  const { assets, execution } = data;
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
        <title>Execution Evidence Detail | MC STAP</title>
        <link rel="stylesheet" href="/static/css/execution_report_detail.css" />
      </Head>
      <div className="page-header">
        <div className="page-title">Execution Evidence Detail</div>
        <a href="/reports/executions" className="back-btn">
          ← Back to Evidence List
        </a>
      </div>
      {execution ? (
        <>
          <div className="card">
            <h2>Summary</h2>
            <p>
              <strong>Execution Evidence ID:</strong>
              {execution?.[0]}
            </p>
            <p>
              <strong>Test Case Database ID:</strong>
              {execution?.[1]}
            </p>
            <p>
              <strong>Test Case:</strong>
              {execution?.[2] || "-"}
            </p>
            <p>
              <strong>Title:</strong>
              {execution?.[3] || "-"}
            </p>
            <p>
              <strong>Status:</strong>
              {execution?.[4] == "SUCCESS" ? (
                <>
                  <span className="status-success">✅ SUCCESS</span>
                </>
              ) : (
                <>{execution?.[4]}</>
              )}
            </p>
            <p>
              <strong>Duration:</strong>
              {execution?.[9] != null ? (
                <>
                  <span className="duration-badge">{execution?.[9]} sec</span>
                </>
              ) : (
                <>
                  <span className="empty-text">-</span>
                </>
              )}
            </p>
            <p>
              <strong>Started At:</strong>
              {execution?.[6]}
            </p>
            <p>
              <strong>Ended At:</strong>
              {execution?.[7]}
            </p>
            <p>
              <strong>Created At:</strong>
              {execution?.[8]}
            </p>
          </div>
          <div className="card">
            <h2>Execution Target</h2>
            {execution?.[11] ? (
              <>
                <p>
                  <strong>SDC ID:</strong>
                  {execution?.[10]}
                </p>
                <p>
                  <strong>SDC Name:</strong>
                  {execution?.[11]}
                </p>
                <p>
                  <strong>Environment:</strong>
                  {execution?.[12]}
                </p>
                <p>
                  <strong>SAP Logon Entry:</strong>
                  {execution?.[13]}
                </p>
                <p>
                  <strong>SAP System ID:</strong>
                  {execution?.[14] || "-"}
                </p>
                <p>
                  <strong>Client:</strong>
                  {execution?.[15]}
                </p>
                <p>
                  <strong>Language:</strong>
                  {execution?.[16]}
                </p>
              </>
            ) : (
              <>
                <div className="legacy-message">
                  This execution was created before SDC-aware evidence was
                  introduced. No verified system snapshot is available.
                </div>
              </>
            )}
          </div>
          <div className="card">
            <h2>Asset Execution Results</h2>
            <table>
              <thead>
                <tr>
                  <th>Sequence</th>
                  <th>Asset</th>
                  <th>Status</th>
                  <th>Details</th>
                </tr>
              </thead>
              <tbody>
                {(assets ?? []).length
                  ? (assets ?? []).map(
                      (asset: any, index: number, entries: any[]) => (
                        <Fragment key={index}>
                          <tr>
                            <td>{asset?.[0]}</td>
                            <td>{asset?.[1]}</td>
                            <td>
                              {asset?.[2] == "SUCCESS" ? (
                                <>
                                  <span className="status-success">
                                    ✅ SUCCESS
                                  </span>
                                </>
                              ) : (
                                <>{asset?.[2]}</>
                              )}
                            </td>
                            <td>
                              <div className="json-box">
                                {typeof asset?.[3] === "object"
                                  ? JSON.stringify(asset?.[3])
                                  : asset?.[3]}
                              </div>
                            </td>
                          </tr>
                        </Fragment>
                      ),
                    )
                  : null}
              </tbody>
            </table>
          </div>
          <div className="card">
            <h2>Runtime Context</h2>
            {execution?.[5] ? (
              <>
                <div className="runtime-box">
                  {(Object.entries(execution?.[5] ?? {}) ?? []).length
                    ? (Object.entries(execution?.[5] ?? {}) ?? []).map(
                        ([key, value]: any, index: number, entries: any[]) => (
                          <Fragment key={index}>
                            {key} ={" "}
                            {typeof value === "object"
                              ? JSON.stringify(value)
                              : value}
                            {index !== entries?.length - 1 ? <></> : null}
                          </Fragment>
                        ),
                      )
                    : null}
                </div>
              </>
            ) : (
              <>
                <p className="empty-text">No runtime context was saved.</p>
              </>
            )}
          </div>
        </>
      ) : (
        <>
          <div className="card">
            <h2>Execution not found.</h2>
          </div>
        </>
      )}
    </>
  );
}
