import DataTable from "../ui/DataTable";
import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/bw_impact_analysis");
export default function Page({ data, errorMessage }: PageProps) {
  const { analysis, objects, selected_object_id } = data;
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
        <title>BW Impact Analysis</title>
      </Head>
      <div className="container">
        <div className="header-row">
          <h2>BW Impact Analysis</h2>
          <div className="header-actions">
            <a href="/dashboard" className="back-btn">
              Dashboard
            </a>
          </div>
        </div>
        <form action="/bw_impact_analysis" method="get">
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
            <button className="create-btn" type="submit">
              Analyze Impact
            </button>
          </div>
        </form>
        {analysis ? (
          <>
            <div
              className="summary-box"
              style={{
                background: "var(--surface)",
                border: "1px solid #e2e8f0",
                borderRadius: "8px",
                padding: "16px",
                marginBottom: "20px",
                boxShadow: "0 1px 3px rgba(0,0,0,0.05)",
              }}
            >
              <h3>Impact Summary</h3>
              <p>
                <strong>Affected Objects:</strong>
                {analysis?.impact_count}
              </p>
              <p>
                <strong>Dependency Depth:</strong>
                {analysis?.dependency_depth}
              </p>
              <p>
                <strong>Affected Processes:</strong>
                {analysis?.affected_processes?.length}
              </p>
              <p>
                <strong>Affected Owners:</strong>
                {analysis?.affected_owners?.length}
              </p>
              <p>
                <strong>Affected Areas:</strong>
                {analysis?.affected_areas?.length}
              </p>
            </div>
            <div
              className="summary-box"
              style={{
                background: "var(--surface)",
                border: "1px solid #e2e8f0",
                borderRadius: "8px",
                padding: "16px",
                marginBottom: "20px",
              }}
            >
              <h3>Business Impact</h3>
              <p>
                <strong>Business Impact:</strong>
                <span
                  className={
                    "status-badge status-" +
                    analysis?.business_impact?.toLowerCase()
                  }
                >
                  {analysis?.business_impact}
                </span>
              </p>
            </div>
            <div
              className="summary-box"
              style={{
                background: "var(--surface)",
                border: "1px solid #e2e8f0",
                borderRadius: "8px",
                padding: "16px",
                marginBottom: "20px",
              }}
            >
              <h3>Affected Business Processes</h3>
              <ul>
                {(analysis?.affected_processes ?? []).length ? (
                  (analysis?.affected_processes ?? []).map(
                    (process: any, index: number) => (
                      <Fragment key={index}>
                        <li>{process}</li>
                      </Fragment>
                    ),
                  )
                ) : (
                  <>
                    <li>No affected processes found.</li>
                  </>
                )}
              </ul>
            </div>
            <div
              className="summary-box"
              style={{
                background: "var(--surface)",
                border: "1px solid #e2e8f0",
                borderRadius: "8px",
                padding: "16px",
                marginBottom: "20px",
              }}
            >
              <h3>Business Impact Details</h3>
              <div style={{ marginTop: "15px" }}>
                <strong>Affected Processes</strong>
                <ul>
                  {(analysis?.affected_processes ?? []).length
                    ? (analysis?.affected_processes ?? []).map(
                        (process: any, index: number) => (
                          <Fragment key={index}>
                            <li>{process}</li>
                          </Fragment>
                        ),
                      )
                    : null}
                </ul>
              </div>
              <div style={{ marginTop: "15px" }}>
                <strong>Affected Owners</strong>
                <ul>
                  {(analysis?.affected_owners ?? []).length
                    ? (analysis?.affected_owners ?? []).map(
                        (owner: any, index: number) => (
                          <Fragment key={index}>
                            <li>{owner}</li>
                          </Fragment>
                        ),
                      )
                    : null}
                </ul>
              </div>
              <div style={{ marginTop: "15px" }}>
                <strong>Affected Business Areas</strong>
                <ul>
                  {(analysis?.affected_areas ?? []).length
                    ? (analysis?.affected_areas ?? []).map(
                        (area: any, index: number) => (
                          <Fragment key={index}>
                            <li>{area}</li>
                          </Fragment>
                        ),
                      )
                    : null}
                </ul>
              </div>
            </div>
            <DataTable>
              <thead>
                <tr>
                  <th style={{ width: "10%", textAlign: "left" }}>Level</th>
                  <th style={{ width: "30%", textAlign: "left" }}>
                    Source Object
                  </th>
                  <th style={{ width: "30%", textAlign: "left" }}>
                    Relationship
                  </th>
                  <th style={{ width: "30%", textAlign: "left" }}>
                    Target Object
                  </th>
                </tr>
              </thead>
              <tbody>
                {(analysis?.dependencies ?? []).length ? (
                  (analysis?.dependencies ?? []).map(
                    (dep: any, index: number) => (
                      <Fragment key={index}>
                        <tr>
                          <td style={{ textAlign: "left" }}>{dep?.level}</td>
                          <td style={{ textAlign: "left" }}>
                            {dep?.source_object}
                          </td>
                          <td style={{ textAlign: "left" }}>
                            {dep?.relationship_type}
                          </td>
                          <td style={{ textAlign: "left" }}>
                            {dep?.target_object}
                          </td>
                        </tr>
                      </Fragment>
                    ),
                  )
                ) : (
                  <>
                    <tr>
                      <td
                        colSpan={4}
                        className="empty-cell"
                        style={{ textAlign: "center" }}
                      >
                        No downstream impact dependencies found.
                      </td>
                    </tr>
                  </>
                )}
              </tbody>
            </DataTable>
          </>
        ) : null}
      </div>
    </>
  );
}
