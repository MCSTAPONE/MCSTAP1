import DataTable from "../ui/DataTable";
import Head from "next/head";
import { Fragment, useState } from "react";
import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/bw_repository_explorer");
export default function Page({ data, errorMessage }: PageProps) {
  const { rows: records } = data;
  const [query, setQuery] = useState("");

  const rows = (records ?? []).filter((row: any) =>
    Object.values(row)
      .join(" ")
      .toLowerCase()
      .includes(query.trim().toLowerCase()),
  );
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
        <title>BW Repository Explorer</title>
      </Head>
      <header className="header">BW Repository Explorer</header>
      <main className="container">
        <a href="/dashboard" className="back-btn">
          &larr; Dashboard
        </a>
        <h2>BW Repository Objects</h2>
        <p>
          Total Objects: <span id="objectCount">{rows ? rows?.length : 0}</span>
        </p>
        <div className="toolbar">
          <input
            type="text"
            id="searchInput"
            onChange={(event) => setQuery(event.target.value)}
            className="search-input"
            placeholder="Search repository..."
            aria-label="Search repository"
          />
          <button
            type="button"
            className="btn-refresh"
            onClick={() => location.reload()}
          >
            Refresh
          </button>
        </div>
        <DataTable
          searchable={false}
          border={1}
          cellPadding="5"
          cellSpacing="0"
          className="repo-table"
        >
          <thead>
            <tr>
              <th>ID</th>
              <th>Object Name</th>
              <th>Object Type</th>
              <th>SAP Icon</th>
              <th>Children</th>
              <th>Source System</th>
              <th>Last Classified</th>
            </tr>
          </thead>
          <tbody id="repositoryTable">
            {(rows ?? []).length ? (
              (rows ?? []).map((row: any, index: number) => (
                <Fragment key={index}>
                  <tr>
                    <td>{row?.id}</td>
                    <td>{row?.object_name}</td>
                    <td>{row?.object_type}</td>
                    <td>{row?.icon_name}</td>
                    <td>{row?.child_count}</td>
                    <td>{row?.source_system}</td>
                    <td>{row?.last_classified_at}</td>
                  </tr>
                </Fragment>
              ))
            ) : (
              <>
                <tr id="noDataRow">
                  <td colSpan={7} style={{ textAlign: "center" }}>
                    No objects found.
                  </td>
                </tr>
              </>
            )}
          </tbody>
        </DataTable>
      </main>
    </>
  );
}
