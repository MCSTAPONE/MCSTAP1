import Head from "next/head";

import { pageData, type PageProps } from "../../../lib/pageData";
export const getServerSideProps = pageData("/flow-library/edit/{flow_id}");
export default function Page({ data, errorMessage }: PageProps) {
  const { flow } = data;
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
        <title>Edit Flow</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">
        <h1>Edit Flow</h1>
      </div>
      <div className="container">
        <a href="/flow-library" className="back-btn">
          ← Flow Library
        </a>
        <br />
        <br />
        <form method="post">
          <label>Flow Name</label>
          <br />
          <input
            type="text"
            name="flow_name"
            defaultValue={flow?.[1]}
            required
          />
          <br />
          <br />
          <label>Description</label>
          <br />
          <textarea
            name="description"
            rows={12}
            cols={80}
            defaultValue={flow?.[2]}
          ></textarea>
          <br />
          <br />
          <label>Module</label>
          <br />
          <select name="module" required defaultValue={flow?.[3]}>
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
            <option value="PLM">Product Lifecycle Management (PLM)</option>
            <option value="SCM">Supply Chain Management (SCM)</option>
            <option value="SCM">Procurment (PROC)</option>
          </select>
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
