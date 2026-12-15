import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../../lib/pageData";
export const getServerSideProps = pageData("/executions/{execution_id}");
export default function Page({ data, errorMessage }: PageProps) {
  const { details, execution } = data;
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
        <title>Execution Details</title>
        <link rel="stylesheet" href="/static/css/execution_detail.css" />
      </Head>
      <div className="box">
        <h2>Execution Details</h2>
        <p>
          <b>Execution ID:</b> {execution?.[0]}
        </p>
        <p>
          <b>Test Case:</b> {execution?.[1]}
        </p>
        <p>
          <b>Start Time:</b> {execution?.[2]}
        </p>
        <p>
          <b>End Time:</b> {execution?.[3]}
        </p>
        <p>
          <b>Duration:</b> {execution?.[4]} seconds
        </p>
        <p>
          <b>Status:</b>
          {execution?.[5] == "SUCCESS" ? (
            <>
              <span className="status-badge success">SUCCESS</span>
            </>
          ) : execution?.[5] == "FAILED" ? (
            <>
              <span className="status-badge failed">FAILED</span>
            </>
          ) : (
            <>
              <span>{execution?.[5]}</span>
            </>
          )}
        </p>
      </div>
      <div className="box">
        <h2>Asset Execution Details</h2>
        <table>
          <thead>
            <tr>
              <th>Sequence</th>
              <th>Asset</th>
              <th>Status</th>
              <th>Result</th>
            </tr>
          </thead>
          <tbody>
            {(details ?? []).length ? (
              (details ?? []).map((row: any, index: number) => (
                <Fragment key={index}>
                  <tr>
                    <td>{row?.[1]}</td>
                    <td>{row?.[0]}</td>
                    <td>
                      {row?.[2] == "SUCCESS" ? (
                        <>
                          <span className="status-badge success">SUCCESS</span>
                        </>
                      ) : row?.[2] == "FAILED" ? (
                        <>
                          <span className="status-badge failed">FAILED</span>
                        </>
                      ) : (
                        <>{row?.[2]}</>
                      )}
                    </td>
                    <td>{row?.[3]}</td>
                  </tr>
                </Fragment>
              ))
            ) : (
              <>
                <tr>
                  <td colSpan={4} className="no-data">
                    No asset execution details found.
                  </td>
                </tr>
              </>
            )}
          </tbody>
        </table>
      </div>
    </>
  );
}
