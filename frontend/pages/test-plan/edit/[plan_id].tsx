import DeleteLink from "../../../ui/DeleteLink";
import DataTable from "../../../ui/DataTable";
import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../../../lib/pageData";
export const getServerSideProps = pageData("/test-plan/edit/{plan_id}");
export default function Page({ data, errorMessage }: PageProps) {
  const {
    available_sdcs,
    available_test_cases,
    plan,
    readiness,
    resource_count,
    resources,
    target_count,
    targets,
    test_case_count,
    test_cases,
  } = data;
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
        <title>Test Plan Workbench</title>
      </Head>
      <div className="container">
        <div className="page-header">
          <h2 className="page-title">Test Plan Workbench</h2>
        </div>
        <div className="section-card">
          <h2 className="section-title">Plan Summary</h2>
          <DataTable className="objectives-table summary-table">
            <tbody>
              <tr>
                <td style={{ width: "250px" }}>
                  <strong>Resources Assigned</strong>
                </td>
                <td>{resource_count}</td>
              </tr>
              <tr>
                <td>
                  <strong>Target Systems</strong>
                </td>
                <td>{target_count}</td>
              </tr>
              <tr>
                <td>
                  <strong>Test Cases Assigned</strong>
                </td>
                <td>{test_case_count}</td>
              </tr>
              <tr>
                <td>
                  <strong>Execution Readiness</strong>
                </td>
                <td>
                  <span
                    className={
                      "status-badge " +
                      (readiness == "READY"
                        ? "status-approved"
                        : "status-review")
                    }
                  >
                    {readiness}
                  </span>
                </td>
              </tr>
            </tbody>
          </DataTable>
        </div>
        <div className="section-card">
          <h2 className="section-title">Plan Details</h2>
          <div className="grid-2">
            <div>
              <div className="form-row">
                <label>Plan ID</label>
                <input
                  type="text"
                  defaultValue={plan?.[0]}
                  readOnly
                  className="readonly-input"
                />
              </div>
              <div className="form-row">
                <label>Strategy</label>
                <input
                  type="text"
                  defaultValue={plan?.[1]}
                  readOnly
                  className="readonly-input"
                />
              </div>
              <div className="form-row">
                <label>Plan Name</label>
                <input
                  type="text"
                  defaultValue={plan?.[2]}
                  readOnly
                  className="readonly-input"
                />
              </div>
            </div>
            <div>
              <div className="form-row">
                <label>Cycle Name</label>
                <input
                  type="text"
                  defaultValue={plan?.[3]}
                  readOnly
                  className="readonly-input"
                />
              </div>
              <div className="form-row">
                <label>Status</label>
                <div className="status-wrapper">
                  <span
                    className={
                      "status-badge status-" + plan?.[6]?.toLowerCase()
                    }
                  >
                    {plan?.[6]}
                  </span>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div className="section-card">
          <h2 className="section-title">Resources</h2>
          <form
            method="post"
            action="/test-plan/resource/add"
            className="objective-form"
          >
            <input type="hidden" name="plan_id" defaultValue={plan?.[0]} />
            <div className="grid-2">
              <div className="form-row">
                <label htmlFor="resource_name">Resource Name</label>
                <input
                  type="text"
                  id="resource_name"
                  name="resource_name"
                  placeholder="e.g. Biranchi"
                  required
                />
              </div>
              <div className="form-row">
                <label htmlFor="role_name">Role</label>
                <select id="role_name" name="role_name" required>
                  <option value="Tester">Tester</option>
                  <option value="Lead">Lead</option>
                  <option value="Business User">Business User</option>
                  <option value="SME">SME</option>
                </select>
              </div>
            </div>
            <div className="btn-row">
              <button type="submit" className="save-btn">
                Add Resource
              </button>
              <a href="/test-plan" className="cancel-btn">
                Back
              </a>
            </div>
          </form>
          <DataTable className="objectives-table">
            <thead>
              <tr>
                <th>Resource Name</th>
                <th style={{ width: "200px" }}>Role</th>
                <th style={{ width: "100px", textAlign: "center" }}>Action</th>
              </tr>
            </thead>
            <tbody>
              {(resources ?? []).length ? (
                (resources ?? []).map((resource: any, index: number) => (
                  <Fragment key={index}>
                    <tr>
                      <td>
                        <strong>{resource?.[1]}</strong>
                      </td>
                      <td>{resource?.[2]}</td>
                      <td style={{ textAlign: "center" }}>
                        <DeleteLink
                          href={"/test-plan/resource/delete/" + resource?.[0]}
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
                    <td colSpan={3} className="empty-cell">
                      No resources assigned to this plan yet.
                    </td>
                  </tr>
                </>
              )}
            </tbody>
          </DataTable>
        </div>
        <div className="section-card">
          <h2 className="section-title">Target Systems</h2>
          <form
            method="post"
            action="/test-plan/target/add"
            className="objective-form"
          >
            <input type="hidden" name="plan_id" defaultValue={plan?.[0]} />
            <div className="grid-2">
              <div className="form-row">
                <label htmlFor="sdc_id">SDC Target</label>
                <select id="sdc_id" name="sdc_id" required defaultValue="">
                  <option value="" disabled>
                    -- Select Target System --
                  </option>
                  {(available_sdcs ?? []).length
                    ? (available_sdcs ?? []).map((sdc: any, index: number) => (
                        <Fragment key={index}>
                          <option value={sdc?.[0]}>{sdc?.[1]}</option>
                        </Fragment>
                      ))
                    : null}
                </select>
              </div>
            </div>
            <div className="btn-row">
              <button type="submit" className="save-btn">
                Add Target
              </button>
            </div>
          </form>
          <DataTable className="objectives-table">
            <thead>
              <tr>
                <th>SDC Name</th>
                <th style={{ width: "200px" }}>Environment</th>
                <th style={{ width: "100px", textAlign: "center" }}>Action</th>
              </tr>
            </thead>
            <tbody>
              {(targets ?? []).length ? (
                (targets ?? []).map((target: any, index: number) => (
                  <Fragment key={index}>
                    <tr>
                      <td>
                        <strong>{target?.[1]}</strong>
                      </td>
                      <td>{target?.[2]}</td>
                      <td style={{ textAlign: "center" }}>
                        <DeleteLink
                          href={"/test-plan/target/delete/" + target?.[0]}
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
                    <td colSpan={3} className="empty-cell">
                      No target systems assigned to this plan yet.
                    </td>
                  </tr>
                </>
              )}
            </tbody>
          </DataTable>
        </div>
        <div className="section-card">
          <h2 className="section-title">Assigned Test Cases</h2>
          <form
            method="post"
            action="/test-plan/test-case/add"
            className="objective-form"
          >
            <input type="hidden" name="plan_id" defaultValue={plan?.[0]} />
            <div className="grid-2">
              <div className="form-row">
                <label htmlFor="test_case_id">Test Case</label>
                <select
                  id="test_case_id"
                  name="test_case_id"
                  required
                  defaultValue=""
                >
                  <option value="" disabled>
                    -- Select Test Case --
                  </option>
                  {(available_test_cases ?? []).length
                    ? (available_test_cases ?? []).map(
                        (tc: any, index: number) => (
                          <Fragment key={index}>
                            <option value={tc?.[0]}>
                              {tc?.[0]} - {tc?.[1]}
                            </option>
                          </Fragment>
                        ),
                      )
                    : null}
                </select>
              </div>
            </div>
            <div className="btn-row">
              <button type="submit" className="save-btn">
                Add Test Case
              </button>
            </div>
          </form>
          <DataTable className="objectives-table">
            <thead>
              <tr>
                <th style={{ width: "140px" }}>Test Case ID</th>
                <th>Title</th>
                <th style={{ width: "100px", textAlign: "center" }}>Action</th>
              </tr>
            </thead>
            <tbody>
              {(test_cases ?? []).length ? (
                (test_cases ?? []).map((tc: any, index: number) => (
                  <Fragment key={index}>
                    <tr>
                      <td>
                        <strong>{tc?.[1]}</strong>
                      </td>
                      <td>{tc?.[2]}</td>
                      <td style={{ textAlign: "center" }}>
                        <DeleteLink
                          href={"/test-plan/test-case/delete/" + tc?.[0]}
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
                    <td colSpan={3} className="empty-cell">
                      No test cases assigned to this plan yet.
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
