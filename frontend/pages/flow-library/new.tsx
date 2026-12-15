import { pageData, type PageProps } from "../../lib/pageData";
export const getServerSideProps = pageData("/flow-library/new");
import Head from "next/head";

export default function Page({ errorMessage }: PageProps) {
  if (errorMessage) return <p role="alert">{errorMessage}</p>;
  return (
    <>
      <Head>
        <title>Create New Flow</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">
        <h1>Create New Flow</h1>
      </div>
      <div className="container">
        <a href="/flow-library" className="back-btn">
          ← Flow Library
        </a>
        <form method="post">
          <label>Flow Name</label>
          <br />
          <input type="text" name="flow_name" required />
          <br />
          <br />
          <label>Description</label>
          <br />
          <textarea
            name="description"
            rows={4}
            cols={60}
            defaultValue=""
          ></textarea>
          <br />
          <br />
          <label>Module</label>
          <br />
          <select name="module" required>
            <option value="">Select Module</option>
            <option value="PM">Plant Maintenance (PM)</option>
            <option value="MM">Material Management (MM)</option>
            <option value="CO">Controlling (CO)</option>
            <option value="FI">Finance (FI)</option>
            <option value="SD">Sales & Distribution (SD)</option>
            <option value="PP">Production Planning (PP)</option>
            <option value="QM">Quality Management (QM)</option>
            <option value="WM">Warehouse Management (WM)</option>
            <option value="TR">Tresury (TR)</option>
            <option value="LO">Logistic (LO)</option>
            <option value="PLM">Product Lifecycle Management (PLM)</option>
            <option value="SCM">Supply Chain Management (SCM)</option>
            <option value="PROC">Procurment (PROC)</option>
            <option value="E2E">End To End (E2E)</option>
          </select>
          <br />
          <br />
          <button type="submit" className="back-btn">
            Save Flow
          </button>
        </form>
      </div>
    </>
  );
}
