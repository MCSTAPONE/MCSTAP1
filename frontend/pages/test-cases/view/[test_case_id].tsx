import Head from "next/head";

import { pageData, type PageProps } from "../../../lib/pageData";
export const getServerSideProps = pageData("/test-cases/view/{test_case_id}");
export default function Page({ data, errorMessage }: PageProps) {
  const { row } = data;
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
        <title>View Test Case</title>
        <link rel="stylesheet" href="/static/css/view_test_cases.css" />
      </Head>
      <div className="container">
        <div className="top-nav">
          <a href="/test-cases" className="back-btn">
            <span>&larr;</span> Back to Test Cases
          </a>
        </div>
        <div className="card">
          <div className="card-header">
            <h2>Test Case Details</h2>
          </div>
          <div className="card-body">
            <div className="details-table">
              <div className="detail-row">
                <span className="detail-label">Test Case ID</span>
                <span className="detail-value">
                  <strong>
                    {row && row?.length > 0 && row?.[0] ? row?.[0] : "N/A"}
                  </strong>
                </span>
              </div>
              <div className="detail-row">
                <span className="detail-label">Title</span>
                <span className="detail-value">
                  {row && row?.length > 1 && row?.[1] ? row?.[1] : "N/A"}
                </span>
              </div>
              <div className="detail-row">
                <span className="detail-label">Module</span>
                <span className="detail-value badge">
                  {row && row?.length > 2 && row?.[2] ? row?.[2] : "N/A"}
                </span>
              </div>
              <div className="detail-row">
                <span className="detail-label">Flow</span>
                <span className="detail-value">
                  {row && row?.length > 3 && row?.[3] ? row?.[3] : "N/A"}
                </span>
              </div>
              <div className="detail-row">
                <span className="detail-label">Test Data Container</span>
                <span className="detail-value">
                  {row && row?.length > 4 && row?.[4] ? row?.[4] : "N/A"}
                </span>
              </div>
              <div className="detail-row">
                <span className="detail-label">System Data Container</span>
                <span className="detail-value">
                  {row && row?.length > 5 && row?.[5] ? row?.[5] : "N/A"}
                </span>
              </div>
              <div className="detail-row">
                <span className="detail-label">Environment</span>
                <span className="detail-value">
                  {row && row?.length > 6 && row?.[6] ? row?.[6] : "N/A"}
                </span>
              </div>
              <div className="detail-row">
                <span className="detail-label">Client</span>
                <span className="detail-value">
                  {row && row?.length > 7 && row?.[7] ? row?.[7] : "N/A"}
                </span>
              </div>
              <div className="detail-row">
                <span className="detail-label">Language</span>
                <span className="detail-value">
                  {row && row?.length > 8 && row?.[8] ? row?.[8] : "N/A"}
                </span>
              </div>
              <div className="detail-row">
                <span className="detail-label">Priority</span>
                <span className="detail-value">
                  {row && row?.length > 9 && row?.[9] ? row?.[9] : "N/A"}
                </span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </>
  );
}
