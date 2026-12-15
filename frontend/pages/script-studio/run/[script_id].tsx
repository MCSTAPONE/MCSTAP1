import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../../../lib/pageData";
export const getServerSideProps = pageData("/script-studio/run/{script_id}");
export default function Page({ data, errorMessage }: PageProps) {
  const { logs, script_id } = data;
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
        <title>Execution Result</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">Script Execution Result</div>
      <a href={"/script-studio/script/" + script_id} className="back-btn">
        ← Back
      </a>
      <div className="table-container">
        <h2>Execution Log</h2>
        <table className="test-table">
          <tbody>
            <tr>
              <th>Message</th>
            </tr>
            {(logs ?? []).length
              ? (logs ?? []).map((log: any, index: number) => (
                  <Fragment key={index}>
                    <tr>
                      <td>
                        {typeof log === "object" ? JSON.stringify(log) : log}
                      </td>
                    </tr>
                  </Fragment>
                ))
              : null}
          </tbody>
        </table>
      </div>
    </>
  );
}
