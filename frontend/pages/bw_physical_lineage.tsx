import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/bw_physical_lineage");
export default function Page({ data, errorMessage }: PageProps) {
  const { infoobject, objects, rows } = data;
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
        <title>BW Physical Lineage</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">BW Physical Lineage Explorer</div>
      <a href="/dashboard" className="back-btn">
        Dashboard
      </a>
      <div className="table-container">
        <h2>Physical BW Metadata Lineage</h2>
        <form method="GET" action="">
          <label>Select InfoObject:</label>
          <select name="infoobject" defaultValue={infoobject}>
            {(objects ?? []).length
              ? (objects ?? []).map((obj: any, index: number) => (
                  <Fragment key={index}>
                    <option value={obj?.infoobject_name}>
                      {obj?.infoobject_name}
                    </option>
                  </Fragment>
                ))
              : null}
          </select>
          <button type="submit" className="back-btn">
            Analyze
          </button>
        </form>
        {infoobject ? (
          <>
            <h3>Selected InfoObject: {infoobject}</h3>
          </>
        ) : null}
        <table>
          <thead>
            <tr>
              <th>InfoObject</th>
              <th>Query</th>
              <th>Process Chain</th>
            </tr>
          </thead>
          <tbody>
            {(rows ?? []).length
              ? (rows ?? []).map((row: any, index: number) => (
                  <Fragment key={index}>
                    <tr>
                      <td>{row?.infoobject}</td>
                      <td>{row?.query}</td>
                      <td>{row?.chain}</td>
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
