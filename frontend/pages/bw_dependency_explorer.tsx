import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/bw_dependency_explorer");
export default function Page({ data, errorMessage }: PageProps) {
  const { objects, relationships, selected_object_id } = data;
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
        <title>BW Dependency Explorer</title>
        <link rel="stylesheet" href="/static/css/list.css" />
      </Head>
      <div className="container">
        <div className="header-row">
          <h2>BW Dependency Explorer</h2>
          <div className="header-actions">
            <a href="/dashboard" className="back-btn">
              Dashboard
            </a>
          </div>
        </div>
        <form action="/bw_dependency_explorer" method="get">
          <div
            className="form-group"
            style={{
              display: "flex",
              gap: "12px",
              alignItems: "center",
              marginBottom: "20px",
            }}
          >
            <label htmlFor="object_id">Select BW Object:</label>
            <select
              id="object_id"
              name="object_id"
              required
              style={{
                padding: "8px 12px",
                borderRadius: "6px",
                border: "1px solid #cbd5e1",
              }}
              defaultValue={selected_object_id ?? ""}
            >
              <option value="" disabled>
                Select Object
              </option>
              {(objects ?? []).length
                ? (objects ?? []).map((obj: any, index: number) => (
                    <Fragment key={index}>
                      <option value={obj?.id}>{obj?.bw_object_name}</option>
                    </Fragment>
                  ))
                : null}
            </select>
            <button type="submit" className="create-btn">
              Analyze
            </button>
          </div>
        </form>
        <table>
          <thead>
            <tr>
              <th style={{ width: "35%", textAlign: "left" }}>Source Object</th>
              <th style={{ width: "30%", textAlign: "left" }}>Relationship</th>
              <th style={{ width: "35%", textAlign: "left" }}>Target Object</th>
            </tr>
          </thead>
          <tbody>
            {(relationships ?? []).length ? (
              (relationships ?? []).map((row: any, index: number) => (
                <Fragment key={index}>
                  <tr>
                    <td style={{ textAlign: "left" }}>{row?.source_object}</td>
                    <td style={{ textAlign: "left" }}>
                      {row?.relationship_type}
                    </td>
                    <td style={{ textAlign: "left" }}>{row?.target_object}</td>
                  </tr>
                </Fragment>
              ))
            ) : (
              <>
                <tr>
                  <td
                    colSpan={3}
                    className="empty-cell"
                    style={{ textAlign: "center" }}
                  >
                    No dependencies found.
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
