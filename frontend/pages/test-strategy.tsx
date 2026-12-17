import DeleteLink from "../ui/DeleteLink";
import DataTable from "../ui/DataTable";
import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/test-strategy");
export default function Page({ data, errorMessage }: PageProps) {
  const { strategies } = data;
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
        <title>Test Strategy Management</title>
      </Head>
      <div className="container">
        <div className="header-row">
          <h2>Test Strategy Management</h2>
          <div className="header-actions">
            <a href="/dashboard" className="back-btn">
              Dashboard
            </a>
            <a href="/test-strategy/create" className="create-btn">
              + Create Strategy
            </a>
          </div>
        </div>
        <DataTable>
          <thead>
            <tr>
              <th style={{ width: "80px" }}>ID</th>
              <th>Name</th>
              <th>Project</th>
              <th style={{ width: "90px" }}>Release</th>
              <th>Module</th>
              <th style={{ width: "110px" }}>Type</th>
              <th style={{ width: "130px" }}>Owner</th>
              <th style={{ width: "110px" }}>Status</th>
              <th style={{ width: "140px", textAlign: "center" }}>Action</th>
            </tr>
          </thead>
          <tbody>
            {(strategies ?? []).length ? (
              (strategies ?? []).map((strategy: any, index: number) => (
                <Fragment key={index}>
                  <tr>
                    <td>
                      <strong>{strategy?.[0]}</strong>
                    </td>
                    <td>{strategy?.[1]}</td>
                    <td>{strategy?.[2]}</td>
                    <td>{strategy?.[3]}</td>
                    <td>{strategy?.[4]}</td>
                    <td>{strategy?.[5]}</td>
                    <td>{strategy?.[6]}</td>
                    <td>
                      <span
                        className={
                          "status-badge status-" + strategy?.[7]?.toLowerCase()
                        }
                      >
                        {strategy?.[7]}
                      </span>
                    </td>
                    <td style={{ textAlign: "center" }}>
                      <a
                        href={"/test-strategy/edit/" + strategy?.[0]}
                        className="edit-btn"
                      >
                        Edit
                      </a>
                      <DeleteLink
                        href={"/test-strategy/delete/" + strategy?.[0]}
                        className="delete-btn"
                      >
                        Delete
                      </DeleteLink>
                    </td>
                  </tr>
                </Fragment>
              ))
            ) : (
              <>
                <tr>
                  <td colSpan={9} className="empty-cell">
                    No strategies found. Click "+ Create Strategy" to add one.
                  </td>
                </tr>
              </>
            )}
          </tbody>
        </DataTable>
      </div>
    </>
  );
}
