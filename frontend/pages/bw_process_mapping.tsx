import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/bw_process_mapping");
export default function Page({ data, errorMessage }: PageProps) {
  const { mappings } = data;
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
        <title>BW Process Mapping</title>
        <link rel="stylesheet" href="/static/css/list.css" />
      </Head>
      <div className="container">
        <div className="header-row">
          <h2>BW Process Mapping</h2>
          <div className="header-actions">
            <a href="/dashboard" className="back-btn">
              Dashboard
            </a>
            <a href="/bw_process_mapping/create" className="create-btn">
              + Create Mapping
            </a>
          </div>
        </div>
        <table>
          <thead>
            <tr>
              <th style={{ width: "10%", textAlign: "left" }}>ID</th>
              <th style={{ width: "25%", textAlign: "left" }}>BW Object</th>
              <th style={{ width: "25%", textAlign: "left" }}>
                Business Process
              </th>
              <th style={{ width: "25%", textAlign: "left" }}>Process Owner</th>
              <th style={{ width: "15%", textAlign: "left" }}>Impact Level</th>
            </tr>
          </thead>
          <tbody>
            {(mappings ?? []).length ? (
              (mappings ?? []).map((item: any, index: number) => (
                <Fragment key={index}>
                  <tr>
                    <td style={{ textAlign: "left" }}>
                      <strong>{item?.id}</strong>
                    </td>
                    <td style={{ textAlign: "left" }}>
                      {item?.bw_object_name}
                    </td>
                    <td style={{ textAlign: "left" }}>{item?.process_name}</td>
                    <td style={{ textAlign: "left" }}>{item?.process_owner}</td>
                    <td style={{ textAlign: "left" }}>
                      <span
                        className={
                          "status-badge status-" +
                          item?.impact_level?.toLowerCase()
                        }
                      >
                        {item?.impact_level}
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
                    No mappings found.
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
