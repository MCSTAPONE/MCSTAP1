import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/test-scripts");
export default function Page({ data, errorMessage }: PageProps) {
  const { scripts } = data;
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
        <title>Test Script Library</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">Test Script Library</div>
      <a href="/dashboard" className="back-btn">
        ← Dashboard
      </a>
      <div className="table-container">
        <h2>Available Automation Scripts</h2>
        <table className="test-table">
          <thead>
            <tr>
              <th>Script Name</th>
              <th>Module</th>
              <th>Transaction</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            {(scripts ?? []).length
              ? (scripts ?? []).map((script: any, index: number) => (
                  <Fragment key={index}>
                    <tr>
                      <td>{script?.[0]}</td>
                      <td>{script?.[1]}</td>
                      <td>{script?.[2]}</td>
                      <td>{script?.[3]}</td>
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
