import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/business-area-governance");
export default function Page({ data, errorMessage }: PageProps) {
  const { summary } = data;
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
        <title>Business Area Governance</title>
        <link rel="stylesheet" href="/static/css/list.css" />
      </Head>
      <div className="container">
        <div className="header-row">
          <h2>Business Area Governance</h2>
          <div className="header-actions">
            <a href="/dashboard" className="back-btn">
              Dashboard
            </a>
          </div>
        </div>
        <table>
          <thead>
            <tr>
              <th>Business Area</th>
              <th>Processes</th>
              <th>Coverage %</th>
              <th>Governance Status</th>
            </tr>
          </thead>
          <tbody>
            {(summary ?? []).length
              ? (summary ?? []).map((area: any, index: number) => (
                  <Fragment key={index}>
                    <tr>
                      <td>
                        <strong>{area?.business_area}</strong>
                      </td>
                      <td>{area?.process_count}</td>
                      <td>{area?.coverage}%</td>
                      <td>{area?.status}</td>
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
