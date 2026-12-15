import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/bw_queries");
export default function Page({ data, errorMessage }: PageProps) {
  const { rows } = data;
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
        <title>BW Queries</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">BW Queries</div>
      <a href="/dashboard" className="back-btn">
        &larr; Dashboard
      </a>
      <div className="table-container">
        <h2>Physical BW Queries</h2>
        <p>Source: B4D BW/4HANA</p>
        <p>Total Records: {rows?.length}</p>
        <table>
          <thead>
            <tr>
              <th>ID</th>
              <th>Query Name</th>
              <th>Owner</th>
              <th>Info Area</th>
              <th>Changed By</th>
              <th>Changed On</th>
              <th>Source</th>
            </tr>
          </thead>
          <tbody>
            {(rows ?? []).length
              ? (rows ?? []).map((row: any, index: number) => (
                  <Fragment key={index}>
                    <tr>
                      <td>{row?.id}</td>
                      <td>{row?.query_name}</td>
                      <td>{row?.owner_name}</td>
                      <td>{row?.info_area}</td>
                      <td>{row?.changed_by}</td>
                      <td>{row?.changed_on}</td>
                      <td>{row?.source_system}</td>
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
