import { pageData, type PageProps } from "../../lib/pageData";
export const getServerSideProps = pageData("/test-strategy/create");
import Head from "next/head";

export default function Page({ errorMessage }: PageProps) {
  if (errorMessage) return <p role="alert">{errorMessage}</p>;
  return (
    <>
      <Head>
        <title>Create Test Strategy</title>
        <link rel="stylesheet" href="/static/css/create.css" />
      </Head>
      <div className="container">
        <h2>Create Test Strategy</h2>
        <form method="post" action="/test-strategy/create">
          <div className="form-row">
            <label htmlFor="strategy_id">Strategy ID</label>
            <input
              type="text"
              id="strategy_id"
              name="strategy_id"
              placeholder="TS0001"
              required
            />
          </div>
          <div className="form-row">
            <label htmlFor="strategy_name">Strategy Name</label>
            <input
              type="text"
              id="strategy_name"
              name="strategy_name"
              required
            />
          </div>
          <div className="form-row">
            <label htmlFor="project_name">Project Name</label>
            <input type="text" id="project_name" name="project_name" />
          </div>
          <div className="form-row">
            <label htmlFor="release_name">Release Name</label>
            <input type="text" id="release_name" name="release_name" />
          </div>
          <div className="form-row">
            <label htmlFor="sap_module">SAP Module</label>
            <input type="text" id="sap_module" name="sap_module" />
          </div>
          <div className="form-row">
            <label htmlFor="strategy_type">Strategy Type</label>
            <select id="strategy_type" name="strategy_type">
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
            <input type="text" id="owner" name="owner" />
          </div>
          <div className="form-row">
            <label htmlFor="review_date">Review Date</label>
            <input type="date" id="review_date" name="review_date" />
          </div>
          <div className="form-row">
            <label htmlFor="status">Status</label>
            <select id="status" name="status">
              <option value="DRAFT">DRAFT</option>
              <option value="REVIEW">REVIEW</option>
              <option value="APPROVED">APPROVED</option>
            </select>
          </div>
          <div className="form-actions">
            <button type="submit" className="save-btn">
              Save Strategy
            </button>
            <a href="/test-strategy" className="cancel-btn">
              Cancel
            </a>
          </div>
        </form>
      </div>
    </>
  );
}
