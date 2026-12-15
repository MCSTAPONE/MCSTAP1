import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../../../lib/pageData";
export const getServerSideProps = pageData("/test-cases/edit/{test_case_id}");
export default function Page({ data, errorMessage }: PageProps) {
  const { flows, row, sdcs, tdcs } = data;
  const mod = row && row?.length > 2 ? row?.[2] : "";
  const prio = row && row?.length > 9 ? row?.[9] : "";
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
        <title>Edit Test Case</title>
        <link rel="stylesheet" href="/static/css/edit_test_cases.css" />
      </Head>
      <div className="container">
        <div className="top-nav">
          <a href="/test-cases" className="back-btn">
            <span>&larr;</span> Back to Test Cases
          </a>
        </div>
        <div className="card">
          <div className="card-header">
            <h2>Edit Test Case: {row && row?.length > 0 ? row?.[0] : ""}</h2>
          </div>
          <div className="card-body">
            <form
              action={"/test-cases/edit/" + row?.[0]}
              method="post"
              className="edit-form"
            >
              <div className="form-group">
                <label>Test Case ID</label>
                <input
                  type="text"
                  defaultValue={
                    row && row?.length > 0 && row?.[0] ? row?.[0] : ""
                  }
                  className="form-input"
                  readOnly
                  disabled
                />
              </div>
              <div className="form-group">
                <label>Title</label>
                <input
                  type="text"
                  name="title"
                  defaultValue={
                    row && row?.length > 1 && row?.[1] ? row?.[1] : ""
                  }
                  className="form-input"
                  required
                />
              </div>
              <div className="form-group">
                <label>Module</label>
                <select
                  name="module"
                  className="form-select"
                  defaultValue={mod}
                >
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
                <label>Flow</label>
                <select
                  name="flow_id"
                  className="form-select"
                  defaultValue={row?.[3]}
                >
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
                <label>Test Data Container</label>
                <select
                  name="tdc_id"
                  className="form-select"
                  defaultValue={row?.[5]}
                >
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
                <label>System Data Container</label>
                <select
                  name="sdc_id"
                  className="form-select"
                  defaultValue={row?.[7]}
                >
                  {(sdcs ?? []).length
                    ? (sdcs ?? []).map((sdc: any, index: number) => (
                        <Fragment key={index}>
                          <option value={sdc?.[0]}>{sdc?.[1]}</option>
                        </Fragment>
                      ))
                    : null}
                </select>
              </div>
              <div className="form-group">
                <label>Priority</label>
                <select
                  name="priority"
                  className="form-select"
                  defaultValue={prio}
                >
                  <option value="High">High</option>
                  <option value="Medium">Medium</option>
                  <option value="Low">Low</option>
                </select>
              </div>
              <div className="form-actions">
                <button type="submit" className="save-btn">
                  Save Changes
                </button>
              </div>
            </form>
          </div>
        </div>
      </div>
    </>
  );
}
