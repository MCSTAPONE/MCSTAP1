import Head from "next/head";

import { pageData, type PageProps } from "../../../lib/pageData";
export const getServerSideProps = pageData("/flow-step/edit/{step_id}");
export default function Page({ data, errorMessage }: PageProps) {
  const { step } = data;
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
        <title>Edit Business Step</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">
        <h1>Edit Business Step</h1>
      </div>
      <div className="container">
        <a href={"/flow-library/" + step?.[1]} className="back-btn">
          ← Back
        </a>
        <br />
        <br />
        <div className="card">
          <form method="POST">
            <label htmlFor="sequence_no">Sequence Number</label>
            <br />
            <input
              type="number"
              id="sequence_no"
              name="sequence_no"
              defaultValue={step?.[2]}
              required
            />
            <br />
            <br />
            <label htmlFor="transaction_code">Transaction Code</label>
            <br />
            <input
              type="text"
              id="transaction_code"
              name="transaction_code"
              defaultValue={step?.[3]}
              required
            />
            <br />
            <br />
            <label htmlFor="description">Description</label>
            <br />
            <input
              type="text"
              id="description"
              name="description"
              defaultValue={step?.[4]}
            />
            <br />
            <br />
            <button type="submit" className="back-btn">
              Save Changes
            </button>
          </form>
        </div>
      </div>
    </>
  );
}
