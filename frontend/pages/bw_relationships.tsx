import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/bw_relationships");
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
        <title>BW Relationships</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">BW Relationships</div>
      <a href="/dashboard" className="back-btn">
        &larr; Dashboard
      </a>
      <div className="table-container">
        <h2>Physical BW Relationships</h2>
        <p>Total Records: {rows?.length}</p>
        <table>
          <thead>
            <tr>
              <th>ID</th>
              <th>InfoObject</th>
              <th>Relationship</th>
              <th>Query</th>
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
                      <td>{row?.relationship_type}</td>
                      <td>{row?.query_name}</td>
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
