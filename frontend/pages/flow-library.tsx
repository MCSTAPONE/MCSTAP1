import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/flow-library");
export default function Page({ data, errorMessage }: PageProps) {
  const { flows, search = "", selected_module } = data;
  const filteredFlows = (flows ?? []).filter((flow: any) =>
    String(flow[1]).toLowerCase().includes(search.toLowerCase()),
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
        <title>Flow Library | MC STAP</title>
        <link rel="stylesheet" href="/static/css/flow_library.css" />
      </Head>
      <div className="header">
        <h1>Flow Library</h1>
        <a href="/dashboard" className="nav-btn">
          ← Dashboard
        </a>
      </div>
      <div className="main-container">
        <div className="filter-card">
          <form method="get" className="filter-form">
            <input
              type="text"
              name="search"
              className="search-input"
              defaultValue={search}
              placeholder={"\ud83d\udd0d Search flow name..."}
            />
            <select name="module" id="module" defaultValue={selected_module}>
              <option value="">All Modules</option>
              <option value="PM">Plant Maintenance (PM)</option>
              <option value="MM">Material Management (MM)</option>
              <option value="CO">Controlling (CO)</option>
              <option value="FI">Finance (FI)</option>
              <option value="SD">Sales & Distribution (SD)</option>
              <option value="PP">Production Planning (PP)</option>
              <option value="QM">Quality Management (QM)</option>
              <option value="WM">Warehouse Management (WM)</option>
              <option value="TR">Treasury (TR)</option>
              <option value="LO">Logistics (LO)</option>
              <option value="PLM">Product Lifecycle Mgmt (PLM)</option>
              <option value="SCM">Supply Chain Mgmt (SCM)</option>
              <option value="PROC">Procurement (PROC)</option>
              <option value="E2E">End-To-End (E2E)</option>
            </select>
            <button type="submit" className="btn-primary">
              Search
            </button>
          </form>
          <a href="/flow-library/new" className="btn-primary">
            + New Flow
          </a>
        </div>
        <div className="flow-grid">
          {filteredFlows.length ? (
            filteredFlows.map((flow: any, index: number) => (
              <Fragment key={index}>
                <div className="flow-card">
                  <div>
                    <div className="flow-header">
                      <h3 className="flow-title">{flow?.[1]}</h3>
                      <span className="badge-module">{flow?.[3]}</span>
                    </div>
                    <div className="flow-desc">{flow?.[2]}</div>
                  </div>
                  <div>
                    <div className="flow-meta">
                      <span>Status</span>
                      <span className="status-tag">{flow?.[4]}</span>
                    </div>
                    <div className="card-actions">
                      <a
                        href={"/flow-library/" + flow?.[0]}
                        className="btn-outline"
                      >
                        Open Flow
                      </a>
                      <a
                        href={"/flow-library/edit/" + flow?.[0]}
                        className="btn-secondary"
                      >
                        Edit
                      </a>
                      <a
                        href={"/flow-library/delete/" + flow?.[0]}
                        className="btn-danger"
                        onClick={(e) => {
                          if (
                            !window.confirm(
                              "Are you sure you want to delete this flow?",
                            )
                          )
                            e.preventDefault();
                        }}
                      >
                        Delete
                      </a>
                    </div>
                  </div>
                </div>
              </Fragment>
            ))
          ) : (
            <>
              <div
                style={{
                  gridColumn: "1 / -1",
                  textAlign: "center",
                  padding: "40px",
                  color: "var(--text-muted)",
                  background: "white",
                  borderRadius: "8px",
                }}
              >
                No flows found matching your search criteria.
              </div>
            </>
          )}
        </div>
      </div>
    </>
  );
}
