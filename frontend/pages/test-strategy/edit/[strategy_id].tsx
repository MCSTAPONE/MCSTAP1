import DeleteLink from "../../../ui/DeleteLink";
import DataTable from "../../../ui/DataTable";
import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../../../lib/pageData";
export const getServerSideProps = pageData("/test-strategy/edit/{strategy_id}");
export default function Page({ data, errorMessage }: PageProps) {
  const { objectives, risks, scopes, strategy } = data;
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
        <title>Test Strategy Workbench</title>
      </Head>
      <div className="container">
        <div className="section-card">
          <h2 className="section-title">Test Strategy Details</h2>
          <form method="post" action={"/test-strategy/update/" + strategy?.[0]}>
            <div className="grid-2">
              <div>
                <div className="form-row">
                  <label htmlFor="strategy_id">Strategy ID</label>
                  <input
                    type="text"
                    id="strategy_id"
                    name="strategy_id"
                    defaultValue={strategy?.[0]}
                    readOnly
                    className="readonly-input"
                  />
                </div>
                <div className="form-row">
                  <label htmlFor="strategy_name">Strategy Name</label>
                  <input
                    type="text"
                    id="strategy_name"
                    name="strategy_name"
                    defaultValue={strategy?.[1]}
                    required
                  />
                </div>
                <div className="form-row">
                  <label htmlFor="project_name">Project Name</label>
                  <input
                    type="text"
                    id="project_name"
                    name="project_name"
                    defaultValue={strategy?.[2]}
                  />
                </div>
                <div className="form-row">
                  <label htmlFor="release_name">Release Name</label>
                  <input
                    type="text"
                    id="release_name"
                    name="release_name"
                    defaultValue={strategy?.[3]}
                  />
                </div>
                <div className="form-row">
                  <label htmlFor="status">Status</label>
                  <select
                    id="status"
                    name="status"
                    defaultValue={strategy?.[8]}
                  >
                    <option value="DRAFT">DRAFT</option>
                    <option value="REVIEW">REVIEW</option>
                    <option value="APPROVED">APPROVED</option>
                  </select>
                </div>
              </div>
              <div>
                <div className="form-row">
                  <label htmlFor="sap_module">SAP Module</label>
                  <input
                    type="text"
                    id="sap_module"
                    name="sap_module"
                    defaultValue={strategy?.[4]}
                  />
                </div>
                <div className="form-row">
                  <label htmlFor="strategy_type">Strategy Type</label>
                  <select
                    id="strategy_type"
                    name="strategy_type"
                    defaultValue={strategy?.[5]}
                  >
                    <option value="Functional">Functional</option>
                    <option value="Regression">Regression</option>
                    <option value="Integration">Integration</option>
                    <option value="UAT">UAT</option>
                    <option value="Performance">Performance</option>
                    <option value="Smoke">Smoke</option>
                    <option value="End-to-End">End-to-End</option>
                  </select>
                </div>
                <div className="form-row">
                  <label htmlFor="owner">Owner</label>
                  <input
                    type="text"
                    id="owner"
                    name="owner"
                    defaultValue={strategy?.[6]}
                  />
                </div>
                <div className="form-row">
                  <label htmlFor="review_date">Review Date</label>
                  <input
                    type="date"
                    id="review_date"
                    name="review_date"
                    defaultValue={strategy?.[7]}
                  />
                </div>
              </div>
            </div>
            <div className="form-actions">
              <button type="submit" className="save-btn">
                Update Strategy
              </button>
              <a href="/test-strategy" className="cancel-btn">
                Back
              </a>
            </div>
          </form>
        </div>
        <div className="section-card">
          <h2 className="section-title">Business Objectives</h2>
          <form
            method="post"
            action="/test-strategy/objective/add"
            className="objective-form"
          >
            <input
              type="hidden"
              name="strategy_id"
              defaultValue={strategy?.[0]}
            />
            <div className="grid-2">
              <div className="form-row">
                <label htmlFor="objective_name">Objective Name</label>
                <input
                  type="text"
                  id="objective_name"
                  name="objective_name"
                  placeholder="Enter objective title"
                  required
                />
              </div>
              <div className="form-row">
                <label htmlFor="description">Description</label>
                <input
                  type="text"
                  id="description"
                  name="description"
                  placeholder="Enter description"
                />
              </div>
            </div>
            <div className="btn-row">
              <button type="submit" className="save-btn">
                Add Objective
              </button>
            </div>
          </form>
          <DataTable className="objectives-table">
            <thead>
              <tr>
                <th style={{ width: "80px" }}>ID</th>
                <th style={{ width: "30%" }}>Objective Name</th>
                <th>Description</th>
                <th style={{ width: "100px", textAlign: "center" }}>Action</th>
              </tr>
            </thead>
            <tbody>
              {(objectives ?? []).length ? (
                (objectives ?? []).map((obj: any, index: number) => (
                  <Fragment key={index}>
                    <tr>
                      <td>{obj?.[0]}</td>
                      <td>
                        <strong>{obj?.[1]}</strong>
                      </td>
                      <td>{obj?.[2]}</td>
                      <td style={{ textAlign: "center" }}>
                        <DeleteLink
                          href={"/test-strategy/objective/delete/" + obj?.[0]}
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
                    <td colSpan={4} className="empty-cell">
                      No objectives added yet.
                    </td>
                  </tr>
                </>
              )}
            </tbody>
          </DataTable>
        </div>
        <div className="section-card">
          <h2 className="section-title">Test Scope</h2>
          <form
            method="post"
            action="/test-strategy/scope/add"
            className="objective-form"
          >
            <input
              type="hidden"
              name="strategy_id"
              defaultValue={strategy?.[0]}
            />
            <div className="grid-2">
              <div className="form-row">
                <label htmlFor="scope_type">Scope Type</label>
                <select id="scope_type" name="scope_type">
                  <option value="IN_SCOPE">IN_SCOPE</option>
                  <option value="OUT_SCOPE">OUT_SCOPE</option>
                </select>
              </div>
              <div className="form-row">
                <label htmlFor="process_name">Process Name</label>
                <input
                  type="text"
                  id="process_name"
                  name="process_name"
                  placeholder="e.g. FI"
                  required
                />
              </div>
            </div>
            <div className="btn-row">
              <button type="submit" className="save-btn">
                Add Scope
              </button>
            </div>
          </form>
          <DataTable className="objectives-table">
            <thead>
              <tr>
                <th style={{ width: "80px" }}>ID</th>
                <th style={{ width: "200px" }}>Scope Type</th>
                <th>Process Name</th>
                <th style={{ width: "100px", textAlign: "center" }}>Action</th>
              </tr>
            </thead>
            <tbody>
              {(scopes ?? []).length ? (
                (scopes ?? []).map((scope: any, index: number) => (
                  <Fragment key={index}>
                    <tr>
                      <td>{scope?.[0]}</td>
                      <td>
                        <span
                          className={
                            "" +
                            (scope?.[1] == "IN_SCOPE"
                              ? "scope-in"
                              : "scope-out")
                          }
                        >
                          {scope?.[1]}
                        </span>
                      </td>
                      <td>
                        <strong>{scope?.[2]}</strong>
                      </td>
                      <td style={{ textAlign: "center" }}>
                        <DeleteLink
                          href={"/test-strategy/scope/delete/" + scope?.[0]}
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
                    <td colSpan={4} className="empty-cell">
                      No scope items added yet.
                    </td>
                  </tr>
                </>
              )}
            </tbody>
          </DataTable>
        </div>
        <div className="section-card">
          <h2 className="section-title">Risk Assessment</h2>
          <form
            method="post"
            action="/test-strategy/risk/add"
            className="objective-form"
          >
            <input
              type="hidden"
              name="strategy_id"
              defaultValue={strategy?.[0]}
            />
            <div className="grid-2">
              <div className="form-row">
                <label htmlFor="business_process">Business Process</label>
                <input
                  type="text"
                  id="business_process"
                  name="business_process"
                  placeholder="e.g. Vendor Invoice Processing"
                  required
                />
              </div>
              <div className="grid-2">
                <div className="form-row">
                  <label htmlFor="impact_score">Impact (1-5)</label>
                  <select id="impact_score" name="impact_score">
                    <option value="1">1 - Very Low</option>
                    <option value="2">2 - Low</option>
                    <option value="3">3 - Medium</option>
                    <option value="4">4 - High</option>
                    <option value="5">5 - Critical</option>
                  </select>
                </div>
                <div className="form-row">
                  <label htmlFor="probability_score">Probability (1-5)</label>
                  <select id="probability_score" name="probability_score">
                    <option value="1">1 - Rare</option>
                    <option value="2">2 - Unlikely</option>
                    <option value="3">3 - Moderate</option>
                    <option value="4">4 - Likely</option>
                    <option value="5">5 - Almost Certain</option>
                  </select>
                </div>
              </div>
            </div>
            <div className="btn-row">
              <button type="submit" className="save-btn">
                Add Risk
              </button>
            </div>
          </form>
          <DataTable className="objectives-table">
            <thead>
              <tr>
                <th style={{ width: "60px" }}>ID</th>
                <th>Business Process</th>
                <th style={{ width: "90px", textAlign: "center" }}>Impact</th>
                <th style={{ width: "110px", textAlign: "center" }}>
                  Probability
                </th>
                <th style={{ width: "100px", textAlign: "center" }}>
                  Risk Score
                </th>
                <th style={{ width: "110px", textAlign: "center" }}>
                  Risk Level
                </th>
                <th style={{ width: "100px", textAlign: "center" }}>Action</th>
              </tr>
            </thead>
            <tbody>
              {(risks ?? []).length ? (
                (risks ?? []).map((risk: any, index: number) => (
                  <Fragment key={index}>
                    <tr>
                      <td>{risk?.[0]}</td>
                      <td>
                        <strong>{risk?.[1]}</strong>
                      </td>
                      <td style={{ textAlign: "center" }}>{risk?.[2]}</td>
                      <td style={{ textAlign: "center" }}>{risk?.[3]}</td>
                      <td style={{ textAlign: "center" }}>
                        <strong>{risk?.[4]}</strong>
                      </td>
                      <td style={{ textAlign: "center" }}>{risk?.[5]}</td>
                      <td style={{ textAlign: "center" }}>
                        <DeleteLink
                          href={"/test-strategy/risk/delete/" + risk?.[0]}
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
                    <td colSpan={7} className="empty-cell">
                      No risk assessments added yet.
                    </td>
                  </tr>
                </>
              )}
            </tbody>
          </DataTable>
        </div>
      </div>
    </>
  );
}
