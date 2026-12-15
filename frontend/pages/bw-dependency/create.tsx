import { pageData, type PageProps } from "../../lib/pageData";
export const getServerSideProps = pageData("/bw-dependency/create");
import Head from "next/head";

export default function Page({ errorMessage }: PageProps) {
  if (errorMessage) return <p role="alert">{errorMessage}</p>;
  return (
    <>
      <Head>
        <title>Create BW Object</title>
        <link rel="stylesheet" href="/static/css/create.css" />
      </Head>
      <div className="form-container">
        <div className="form-header">
          <h2>Create BW Object</h2>
        </div>
        <form method="post">
          <div className="form-group">
            <label htmlFor="bw_object_name">BW Object Name</label>
            <input
              type="text"
              id="bw_object_name"
              name="bw_object_name"
              placeholder="Example: 0COSTCENTER"
              required
            />
          </div>
          <div className="form-group">
            <label htmlFor="bw_object_type">BW Object Type</label>
            <select
              id="bw_object_type"
              name="bw_object_type"
              required
              defaultValue=""
            >
              <option value="" disabled>
                Select Type
              </option>
              <option value="InfoObject">InfoObject</option>
              <option value="ADSO">ADSO</option>
              <option value="Composite Provider">Composite Provider</option>
              <option value="InfoSource">InfoSource</option>
              <option value="Transformation">Transformation</option>
              <option value="DTP">DTP</option>
              <option value="BW Query">BW Query</option>
              <option value="BW Query">BO Report</option>
              <option value="Hierarchy">Hierarchy</option>
              <option value="Process Chain">Process Chain</option>
              <option value="Key Figure">Business Process</option>
              <option value="Characteristic">Characteristic</option>
              <option value="Key Figure">Key Figure</option>
              <option value="Key Figure">Executive Reporting</option>
            </select>
          </div>
          <div className="form-group">
            <label htmlFor="description">Description</label>
            <textarea
              id="description"
              name="description"
              rows={4}
              defaultValue=""
            ></textarea>
          </div>
          <div className="form-group">
            <label htmlFor="owner">Owner</label>
            <input
              type="text"
              id="owner"
              name="owner"
              placeholder="Finance BW Team"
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
            <a href="/bw-dependency" className="cancel-btn">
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
