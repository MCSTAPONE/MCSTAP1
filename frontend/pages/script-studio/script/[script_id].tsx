import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../../../lib/pageData";
export const getServerSideProps = pageData("/script-studio/script/{script_id}");
export default function Page({ data, errorMessage }: PageProps) {
  const { script_id, script_name, steps } = data;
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
        <title>Script Steps</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">Script Steps Builder</div>
      <a href="/script-studio/library" className="back-btn">
        ← Script Library
      </a>
      <div className="table-container">
        <h2>{script_name}</h2>
        <a href={"/script-studio/run/" + script_id} className="back-btn">
          ▶ Run Script
        </a>
        <br />
        <br />
        <form action={"/script-studio/add-step/" + script_id} method="POST">
          <label htmlFor="action_type">Action Type</label>
          <br />
          <select name="action_type" id="action_type">
            <option value="LOGIN">LOGIN</option>
            <option value="START_TRANSACTION">START_TRANSACTION</option>
            <option value="SET_TEXT">SET_TEXT</option>
            <option value="CLICK">CLICK</option>
            <option value="SCREENSHOT">SCREENSHOT</option>
            <option value="VERIFY_TEXT">VERIFY_TEXT</option>
            <option value="LOGOUT">LOGOUT</option>
            <option value="EXECUTE_FLOW">EXECUTE_FLOW</option>
          </select>
          <br />
          <br />
          <label>Parameter Name</label>
          <br />
          <input type="text" name="parameter_name" />
          <br />
          <br />
          <label>Parameter Value</label>
          <br />
          <input type="text" name="parameter_value" />
          <br />
          <br />
          <button type="submit" className="back-btn">
            Add Step
          </button>
        </form>
      </div>
      <div className="table-container">
        <h2>Existing Steps</h2>
        <table className="test-table">
          <thead>
            <tr>
              <th>Seq</th>
              <th>Action</th>
              <th>Parameter</th>
              <th>Value</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {(steps ?? []).length
              ? (steps ?? []).map((row: any, index: number) => (
                  <Fragment key={index}>
                    <tr>
                      <td>{row?.[0]}</td>
                      <td>{row?.[1]}</td>
                      <td>{row?.[2]}</td>
                      <td>{row?.[3]}</td>
                      <td>
                        <a
                          href={
                            "/script-studio/edit-step/" +
                            script_id +
                            "/" +
                            row?.[0]
                          }
                          className="action-icon"
                          title="Edit"
                        >
                          ✏️ Edit
                        </a>
                        |
                        <a
                          href={
                            "/script-studio/delete-step/" +
                            script_id +
                            "/" +
                            row?.[0]
                          }
                          className="action-icon"
                          title="Delete"
                          onClick={(e) => {
                            if (
                              !window.confirm(
                                "Are you sure you want to delete this step?",
                              )
                            )
                              e.preventDefault();
                          }}
                        >
                          🗑️ Delete
                        </a>
                      </td>
                    </tr>
                  </Fragment>
                ))
              : null}
          </tbody>
        </table>
      </div>
    </>
  );
}
