import Head from "next/head";

import { pageData, type PageProps } from "../../../../lib/pageData";
export const getServerSideProps = pageData(
  "/script-studio/edit-step/{script_id}/{step_sequence}",
);
export default function Page({ data, errorMessage }: PageProps) {
  const { parameter_name, parameter_value, script_id, step_sequence } = data;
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
        <title>Edit Step</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">Edit Step</div>
      <a href={"/script-studio/script/" + script_id} className="back-btn">
        ← Back to Script
      </a>
      <div className="table-container">
        <h2>Edit Action</h2>
        <form
          action={"/script-studio/edit-step/" + script_id + "/" + step_sequence}
          method="POST"
        >
          <label>Action Type</label>
          <br />
          <select name="action_type" defaultValue={data.action_type}>
            <option value="LOGIN">LOGIN</option>
            <option value="START_TRANSACTION">START_TRANSACTION</option>
            <option value="SET_TEXT">SET_TEXT</option>
            <option value="CLICK">CLICK</option>
            <option value="SCREENSHOT">SCREENSHOT</option>
            <option value="VERIFY_TEXT">VERIFY_TEXT</option>
            <option value="LOGOUT">LOGOUT</option>
          </select>
          <br />
          <br />
          <label>Parameter Name</label>
          <br />
          <input
            type="text"
            name="parameter_name"
            defaultValue={parameter_name}
          />
          <br />
          <br />
          <label>Parameter Value</label>
          <br />
          <input
            type="text"
            name="parameter_value"
            defaultValue={parameter_value}
          />
          <br />
          <br />
          <button type="submit" className="back-btn">
            Save Changes
          </button>
        </form>
      </div>
    </>
  );
}
