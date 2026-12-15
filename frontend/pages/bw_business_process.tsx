import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/bw_business_process");
export default function Page({ data, errorMessage }: PageProps) {
  const { processes } = data;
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
        <title>BW Business Processes</title>
        <link rel="stylesheet" href="/static/css/list.css" />
      </Head>
      <div className="container">
        <div className="header-row">
          <h2>BW Business Process Registry</h2>
          <div className="header-actions">
            <a href="/dashboard" className="back-btn">
              Dashboard
            </a>
            <a href="/bw_business_process/create" className="create-btn">
              + Create Process
            </a>
          </div>
        </div>
        <table>
          <thead>
            <tr>
              <th style={{ width: "10%", textAlign: "left" }}>ID</th>
              <th style={{ width: "30%", textAlign: "left" }}>Process Name</th>
              <th style={{ width: "25%", textAlign: "left" }}>Process Owner</th>
              <th style={{ width: "20%", textAlign: "left" }}>Business Area</th>
              <th style={{ width: "15%", textAlign: "left" }}>Criticality</th>
            </tr>
          </thead>
          <tbody>
            {(processes ?? []).length ? (
              (processes ?? []).map((item: any, index: number) => (
                <Fragment key={index}>
                  <tr>
                    <td style={{ textAlign: "left" }}>
                      <strong>{item?.id}</strong>
                    </td>
                    <td style={{ textAlign: "left" }}>{item?.process_name}</td>
                    <td style={{ textAlign: "left" }}>{item?.process_owner}</td>
                    <td style={{ textAlign: "left" }}>{item?.business_area}</td>
                    <td style={{ textAlign: "left" }}>
                      <span
                        className={
                          "status-badge status-" +
                          item?.criticality?.toLowerCase()
                        }
                      >
                        {item?.criticality}
                      </span>
                    </td>
                  </tr>
                </Fragment>
              ))
            ) : (
              <>
                <tr>
                  <td
                    colSpan={5}
                    className="empty-cell"
                    style={{ textAlign: "center" }}
                  >
                    No business processes found.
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
