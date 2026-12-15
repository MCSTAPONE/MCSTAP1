import { pageData, type PageProps } from "../../lib/pageData";
export const getServerSideProps = pageData("/bw_business_process/create");
import Head from "next/head";

export default function Page({ errorMessage }: PageProps) {
  if (errorMessage) return <p role="alert">{errorMessage}</p>;
  return (
    <>
      <Head>
        <title>Create Business Process</title>
        <link rel="stylesheet" href="/static/css/create.css" />
      </Head>
      <div className="form-container">
        <div className="form-header">
          <h2>Create Business Process</h2>
        </div>
        <form method="post">
          <div className="form-group">
            <label htmlFor="process_name">Process Name</label>
            <input
              type="text"
              id="process_name"
              name="process_name"
              placeholder="e.g., Financial Month-End Closing"
              required
            />
          </div>
          <div className="form-group">
            <label htmlFor="process_owner">Process Owner</label>
            <input
              type="text"
              id="process_owner"
              name="process_owner"
              placeholder="e.g., John Doe"
              required
            />
          </div>
          <div className="form-group">
            <label htmlFor="business_area">Business Area</label>
            <input
              type="text"
              id="business_area"
              name="business_area"
              placeholder="e.g., Controlling / Finance"
              required
            />
          </div>
          <div className="form-group">
            <label htmlFor="criticality">Criticality</label>
            <select id="criticality" name="criticality" defaultValue="Medium">
              <option value="Low">Low</option>
              <option value="Medium">Medium</option>
              <option value="High">High</option>
              <option value="Critical">Critical</option>
            </select>
          </div>
          <div className="button-group">
            <a href="/bw_business_process" className="cancel-btn">
              Cancel
            </a>
            <button type="submit" className="save-btn">
              Save
            </button>
          </div>
        </form>
      </div>
    </>
  );
}
