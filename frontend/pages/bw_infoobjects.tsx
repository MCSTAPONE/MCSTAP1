import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/bw_infoobjects");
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
        <title>BW InfoObjects</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">BW InfoObjects</div>
      <a href="/dashboard" className="back-btn">
        &larr; Dashboard
      </a>
      <div className="table-container">
        <h2>Physical BW InfoObjects</h2>
        <p>
          Total Records:
          {rows?.length}
        </p>
        <p>Source: B4D BW/4HANA</p>
        <table>
          <thead>
            <tr>
              <th>ID</th>
              <th>InfoObject</th>
              <th>Type</th>
              <th>Status</th>
              <th>Owner</th>
              <th>Application</th>
              <th>Field</th>
              <th>Source</th>
            </tr>
          </thead>
          <tbody>
            {(rows ?? []).length
              ? (rows ?? []).map((row: any, index: number) => (
                  <Fragment key={index}>
                    <tr>
                      <td>{row?.id}</td>
                      <td>{row?.infoobject_name}</td>
                      <td>{row?.object_type}</td>
                      <td>{row?.object_status}</td>
                      <td>{row?.owner_name}</td>
                      <td>{row?.bw_application}</td>
                      <td>{row?.field_name}</td>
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
