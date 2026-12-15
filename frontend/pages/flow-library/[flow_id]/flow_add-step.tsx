import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../../../lib/pageData";
export const getServerSideProps = pageData(
  "/flow-library/{flow_id}/flow_add-step",
);
export default function Page({ data, errorMessage }: PageProps) {
  const { assets, flow_id } = data;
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
        <title>Add Business Step</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">
        <h1>Add Business Step</h1>
      </div>
      <div className="container">
        <a href={"/flow-library/" + flow_id} className="back-btn">
          ← Back
        </a>
        <br />
        <br />
        <div className="card">
          <form method="POST">
            <label htmlFor="sequence_no">Sequence No</label>
            <br />
            <input type="number" id="sequence_no" name="sequence_no" required />
            <br />
            <br />
            <label>Repository Asset</label>
            <br />
            <select name="asset_id" required>
              <option value="">Select Repository Asset</option>
              {(assets ?? []).length
                ? (assets ?? []).map((asset: any, index: number) => (
                    <Fragment key={index}>
                      <option value={asset?.[0]}>
                        {asset?.[1]}|{asset?.[2]}|
                        {typeof asset?.[3] === "object"
                          ? JSON.stringify(asset?.[3])
                          : asset?.[3]}
                      </option>
                    </Fragment>
                  ))
                : null}
            </select>
            <label htmlFor="description">Description</label>
            <br />
            <input
              type="text"
              id="description"
              name="description"
              placeholder="Describe the business step"
            />
            <br />
            <br />
            <button type="submit" className="back-btn">
              Save Step
            </button>
          </form>
        </div>
      </div>
    </>
  );
}
