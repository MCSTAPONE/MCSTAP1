import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/process-strategy");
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
        <title>Process Strategy Mapping</title>
        <link rel="stylesheet" href="/static/css/list.css" />
      </Head>
      <div className="container">
        <div className="header-row">
          <h2>Process Strategy Mapping</h2>
          <div className="header-actions">
            <a href="/dashboard" className="back-btn">
              Dashboard
            </a>
            <a href="/process-strategy/create" className="back-btn">
              + Add Mapping
            </a>
          </div>
        </div>
        <table>
          <thead>
            <tr>
              <th>Business Area</th>
              <th>Business Process</th>
              <th style={{ width: "120px" }}>Strategy ID</th>
              <th>Strategy Name</th>
              <th style={{ width: "120px", textAlign: "center" }}>Action</th>
            </tr>
          </thead>
          <tbody>
            {(mappings ?? []).length ? (
              (mappings ?? []).map((mapping: any, index: number) => (
                <Fragment key={index}>
                  <tr>
                    <td>{mapping?.[2]}</td>
                    <td>
                      <strong>{mapping?.[1]}</strong>
                    </td>
                    <td>{mapping?.[3]}</td>
                    <td>{mapping?.[4]}</td>
                    <td style={{ textAlign: "center" }}>
                      <a href={"/process-strategy/delete/" + mapping?.[0]}>
                        Delete
                      </a>
                    </td>
                  </tr>
                </Fragment>
              ))
            ) : (
              <>
                <tr>
                  <td colSpan={5} className="empty-cell">
                    No mappings found. Click "+ Add Mapping" to create one.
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
