import Head from "next/head";
import { Fragment, useState } from "react";
import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/test-cases");
export default function Page({ data, errorMessage }: PageProps) {
  const { flows, rows: records, sdcs, tdcs } = data;
  const [query, setQuery] = useState("");
  const [moduleFilter, setModuleFilter] = useState("");
  const rows = (records ?? []).filter(
    (row: any) =>
      (!moduleFilter || row[3] === moduleFilter) &&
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
        <title>Test Case Management | MC STAP</title>
        <link rel="stylesheet" href="/static/css/test_cases.css" />
      </Head>
      <div className="header">
        <h1>Test Case Management</h1>
        <a href="/dashboard" className="back-btn">
          ← Dashboard
        </a>
      </div>
      <div className="main-container">
        <div className="card">
          <h2 className="card-title">Create New Test Case</h2>
          <form action="/test-cases/save" method="POST">
            <div className="form-grid">
              <div className="form-group">
                <label htmlFor="title">Title *</label>
                <input
                  type="text"
                  id="title"
                  name="title"
                  placeholder="e.g. Create Purchase Order"
                  required
                />
              </div>
              <div className="form-group">
                <label htmlFor="module">Module *</label>
                <select id="module" name="module" required>
                  <option value="">Select Module</option>
                  <option value="PM">PM</option>
                  <option value="MM">MM</option>
                  <option value="FI">FI</option>
                  <option value="CO">CO</option>
                  <option value="SD">SD</option>
                  <option value="WM">WM</option>
                  <option value="QM">QM</option>
                  <option value="PP">PP</option>
                  <option value="SCM">SCM</option>
                  <option value="LO">LO</option>
                  <option value="TR">TR</option>
                  <option value="PLM">PLM</option>
                  <option value="PROC">PROC</option>
                  <option value="E2E">E2E</option>
                </select>
              </div>
              <div className="form-group">
                <label htmlFor="flow_id">Flow *</label>
                <select id="flow_id" name="flow_id" required>
                  <option value="">Select Flow</option>
                  {(flows ?? []).length
                    ? (flows ?? []).map((flow: any, index: number) => (
                        <Fragment key={index}>
                          <option value={flow?.[0]}>{flow?.[1]}</option>
                        </Fragment>
                      ))
                    : null}
                </select>
              </div>
              <div className="form-group">
                <label htmlFor="tdc_id">Test Data Container *</label>
                <select id="tdc_id" name="tdc_id" required>
                  <option value="">Select TDC</option>
                  {(tdcs ?? []).length
                    ? (tdcs ?? []).map((tdc: any, index: number) => (
                        <Fragment key={index}>
                          <option value={tdc?.[0]}>{tdc?.[1]}</option>
                        </Fragment>
                      ))
                    : null}
                </select>
              </div>
              <div className="form-group">
                <label htmlFor="sdc_id">System Data Container *</label>
                <select id="sdc_id" name="sdc_id" required>
                  <option value="">Select SDC</option>
                  {(sdcs ?? []).length
                    ? (sdcs ?? []).map((sdc: any, index: number) => (
                        <Fragment key={index}>
                          <option value={sdc?.[0]}>
                            {sdc?.[1]}| {sdc?.[2]}| Client {sdc?.[3]}
                          </option>
                        </Fragment>
                      ))
                    : null}
                </select>
                <div
                  style={{
                    marginTop: "6px",
                    color: "#6b7280",
                    fontSize: "12px",
                  }}
                >
                  Select the SAP system and client where the Test Case should
                  execute.
                </div>
              </div>
              <div className="form-group">
                <label htmlFor="priority">Priority *</label>
                <select id="priority" name="priority" required>
                  <option value="High">High</option>
                  <option value="Medium">Medium</option>
                  <option value="Low">Low</option>
                </select>
              </div>
            </div>
            <div className="form-actions">
              <button type="submit" className="btn-submit">
                Save Test Case
              </button>
            </div>
          </form>
        </div>
        <div className="card">
          <h2 className="card-title">Available Test Cases</h2>
          <div className="filter-bar">
            <input
              type="text"
              id="searchInput"
              onChange={(event) => setQuery(event.target.value)}
              className="search-input"
              placeholder={"\ud83d\udd0d Search test cases..."}
            />
            <select
              id="moduleFilter"
              onChange={(event) => setModuleFilter(event.target.value)}
              className="filter-select"
            >
              <option value="">All Modules</option>
              <option value="PM">PM</option>
              <option value="MM">MM</option>
              <option value="FI">FI</option>
              <option value="CO">CO</option>
              <option value="SD">SD</option>
              <option value="WM">WM</option>
              <option value="QM">QM</option>
              <option value="PP">PP</option>
              <option value="SCM">SCM</option>
              <option value="LO">LO</option>
              <option value="TR">TR</option>
              <option value="PLM">PLM</option>
              <option value="PROC">PROC</option>
              <option value="E2E">E2E</option>
            </select>
          </div>
          <div className="table-responsive">
            <table className="test-table">
              <thead>
                <tr>
                  <th>Test Case ID</th>
                  <th>Title</th>
                  <th>Module</th>
                  <th>Flow</th>
                  <th>TDC</th>
                  <th>SDC</th>
                  <th>Priority</th>
                  <th>Actions</th>
                </tr>
              </thead>
              <tbody id="testCaseTable">
                {(rows ?? []).length
                  ? (rows ?? []).map((row: any, index: number) => (
                      <Fragment key={index}>
                        <tr>
                          <td>{row?.[1]}</td>
                          <td>{row?.[2]}</td>
                          <td>{row?.[3]}</td>
                          <td>
                            {row?.[4] ? (
                              <>{row?.[4]}</>
                            ) : (
                              <>
                                <span style={{ color: "#9ca3af" }}>
                                  Not assigned
                                </span>
                              </>
                            )}
                          </td>
                          <td>
                            {row?.[5] ? (
                              <>{row?.[5]}</>
                            ) : (
                              <>
                                <span style={{ color: "#9ca3af" }}>
                                  Not assigned
                                </span>
                              </>
                            )}
                          </td>
                          <td>
                            {row?.[6] ? (
                              <>
                                <span
                                  style={{
                                    display: "inline-block",
                                    padding: "5px 9px",
                                    borderRadius: "999px",
                                    backgroundColor: "#eef2ff",
                                    color: "#3730a3",
                                    fontSize: "12px",
                                    fontWeight: "700",
                                    whiteSpace: "nowrap",
                                  }}
                                >
                                  {row?.[6]}
                                </span>
                              </>
                            ) : (
                              <>
                                <span
                                  style={{
                                    color: "#b45309",
                                    fontWeight: "600",
                                  }}
                                >
                                  Not assigned
                                </span>
                              </>
                            )}
                          </td>
                          <td>{row?.[7]}</td>
                          <td
                            className="action-cell"
                            style={{ justifyContent: "center" }}
                          >
                            <a
                              href={"/test-cases/view/" + row?.[1]}
                              className="action-icon"
                              title="View"
                            >
                              👁️
                            </a>
                            <a
                              href={"/test-cases/edit/" + row?.[1]}
                              className="action-icon"
                              title="Edit"
                            >
                              ✏️
                            </a>
                            <a
                              href={"/test-cases/delete/" + row?.[1]}
                              className="action-icon"
                              title="Delete"
                              onClick={(e) => {
                                if (
                                  !window.confirm(
                                    "Are you sure you want to delete this test case?",
                                  )
                                )
                                  e.preventDefault();
                              }}
                            >
                              🗑️
                            </a>
                            <form
                              action={
                                "/test-cases/" + row?.[0] + "/execute-result"
                              }
                              method="POST"
                              style={{ display: "inline" }}
                            >
                              <button
                                type="submit"
                                className="action-icon"
                                title="Execute"
                                style={{
                                  border: "none",
                                  background: "none",
                                  cursor: "pointer",
                                  padding: "0",
                                }}
                                disabled={!row?.[6]}
                              >
                                ▶️
                              </button>
                            </form>
                          </td>
                        </tr>
                      </Fragment>
                    ))
                  : null}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </>
  );
}
