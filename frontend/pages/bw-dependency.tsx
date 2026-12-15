import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/bw-dependency");
export default function Page({ data, errorMessage }: PageProps) {
  const { objects } = data;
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
        <title>BW Dependency Repository</title>
        <link rel="stylesheet" href="/static/css/list.css" />
      </Head>
      <div className="container">
        <div className="header-row">
          <h2>BW Dependency Repository</h2>
          <div className="header-actions">
            <a href="/dashboard" className="back-btn">
              Dashboard
            </a>
            <a href="/bw-dependency/create" className="create-btn">
              + Create BW Object
            </a>
          </div>
        </div>
        <table>
          <thead>
            <tr>
              <th style={{ width: "80px" }}>ID</th>
              <th>BW Object Name</th>
              <th style={{ width: "180px" }}>Object Type</th>
              <th style={{ width: "180px" }}>Owner</th>
              <th style={{ width: "120px" }}>Criticality</th>
              <th style={{ width: "120px" }}>Status</th>
              <th style={{ width: "150px", textAlign: "center" }}>Action</th>
            </tr>
          </thead>
          <tbody>
            {(objects ?? []).length ? (
              (objects ?? []).map((item: any, index: number) => (
                <Fragment key={index}>
                  <tr>
                    <td>
                      <strong>{item?.id}</strong>
                    </td>
                    <td>{item?.bw_object_name}</td>
                    <td>{item?.bw_object_type}</td>
                    <td>{item?.owner}</td>
                    <td>
                      <span
                        className={
                          "status-badge status-" +
                          item?.criticality?.toLowerCase()
                        }
                      >
                        {item?.criticality}
                      </span>
                    </td>
                    <td>
                      <span className="status-badge status-active">
                        {item?.status}
                      </span>
                    </td>
                    <td style={{ textAlign: "center" }}>
                      <a href={"/bw-dependency/view/" + item?.id}>View</a>
                    </td>
                  </tr>
                </Fragment>
              ))
            ) : (
              <>
                <tr>
                  <td colSpan={7} className="empty-cell">
                    No BW objects found. Click "+ Create BW Object" to begin.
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
