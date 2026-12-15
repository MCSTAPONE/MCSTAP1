import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../../lib/pageData";
export const getServerSideProps = pageData("/bw_process_mapping/create");
export default function Page({ data, errorMessage }: PageProps) {
  const { objects, processes } = data;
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
        <title>Create Process Mapping</title>
        <link rel="stylesheet" href="/static/css/create.css" />
      </Head>
      <div className="form-container">
        <div className="form-header">
          <h2>Create BW Process Mapping</h2>
        </div>
        <form method="post">
          <div className="form-group">
            <label htmlFor="bw_object_id">BW Object</label>
            <select
              id="bw_object_id"
              name="bw_object_id"
              required
              defaultValue=""
            >
              <option value="" disabled>
                Select BW Object
              </option>
              {(objects ?? []).length
                ? (objects ?? []).map((obj: any, index: number) => (
                    <Fragment key={index}>
                      <option value={obj?.id}>{obj?.bw_object_name}</option>
                    </Fragment>
                  ))
                : null}
            </select>
          </div>
          <div className="form-group">
            <label htmlFor="process_id">Business Process</label>
            <select id="process_id" name="process_id" required defaultValue="">
              <option value="" disabled>
                Select Business Process
              </option>
              {(processes ?? []).length
                ? (processes ?? []).map((process: any, index: number) => (
                    <Fragment key={index}>
                      <option value={process?.id}>
                        {process?.process_name}
                      </option>
                    </Fragment>
                  ))
                : null}
            </select>
          </div>
          <div className="form-group">
            <label htmlFor="impact_level">Impact Level</label>
            <select id="impact_level" name="impact_level" defaultValue="Medium">
              <option value="Low">Low</option>
              <option value="Medium">Medium</option>
              <option value="High">High</option>
              <option value="Critical">Critical</option>
            </select>
          </div>
          <div className="button-group">
            <a href="/bw_process_mapping" className="cancel-btn">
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
