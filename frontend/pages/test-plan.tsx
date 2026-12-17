import DeleteLink from "../ui/DeleteLink";
import DataTable from "../ui/DataTable";
import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/test-plan");
export default function Page({ data, errorMessage }: PageProps) {
  const { plans } = data;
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
        <title>Test Plan Management</title>
      </Head>
      <div className="container">
        <div className="header-row">
          <h2>Test Plan Management</h2>
          <div className="header-actions">
            <a href="/dashboard" className="back-btn">
              Dashboard
            </a>
            <a href="/test-plan/create" className="create-btn">
              + Create Plan
            </a>
          </div>
        </div>
        <DataTable>
          <thead>
            <tr>
              <th style={{ width: "90px" }}>Plan ID</th>
              <th>Plan Name</th>
              <th>Strategy</th>
              <th style={{ width: "110px" }}>Cycle</th>
              <th style={{ width: "110px" }}>Start Date</th>
              <th style={{ width: "110px" }}>End Date</th>
              <th style={{ width: "110px" }}>Status</th>
              <th style={{ width: "160px", textAlign: "center" }}>Action</th>
            </tr>
          </thead>
          <tbody>
            {(plans ?? []).length ? (
              (plans ?? []).map((plan: any, index: number) => (
                <Fragment key={index}>
                  <tr>
                    <td>
                      <strong>{plan?.[0]}</strong>
                    </td>
                    <td>{plan?.[1]}</td>
                    <td>{plan?.[6]}</td>
                    <td>{plan?.[2]}</td>
                    <td>{plan?.[3]}</td>
                    <td>{plan?.[4]}</td>
                    <td>
                      <span
                        className={
                          "status-badge status-" + plan?.[5]?.toLowerCase()
                        }
                      >
                        {plan?.[5]}
                      </span>
                    </td>
                    <td style={{ textAlign: "center" }}>
                      <a
                        href={"/test-plan/edit/" + plan?.[0]}
                        className="edit-btn"
                      >
                        Edit
                      </a>
                      <DeleteLink
                        href={"/test-plan/delete/" + plan?.[0]}
                        className="delete-btn"
                      >
                        Delete
                      </DeleteLink>
                    </td>
                  </tr>
                </Fragment>
              ))
            ) : (
              <>
                <tr>
                  <td colSpan={8} className="empty-cell">
                    No test plans found. Click "+ Create Plan" to add one.
                  </td>
                </tr>
              </>
            )}
          </tbody>
        </DataTable>
      </div>
    </>
  );
}
