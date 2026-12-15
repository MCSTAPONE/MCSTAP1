import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../../lib/pageData";
export const getServerSideProps = pageData("/script-studio/library");
export default function Page({ data, errorMessage }: PageProps) {
  const { scripts } = data;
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
        <title>Script Library</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">Script Library</div>
      <a href="/script-studio" className="back-btn">
        ← Script Studio
      </a>
      <div className="section">
        <a href="/script-studio/builder">
          <button type="button">Create New Script</button>
        </a>
      </div>
      <div className="table-container">
        <h2>Available Scripts</h2>
        <table className="test-table">
          <thead>
            <tr>
              <th>Script ID</th>
              <th>Name</th>
              <th>Module</th>
              <th>T-Code</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            {(scripts ?? []).length
              ? (scripts ?? []).map((row: any, index: number) => (
                  <Fragment key={index}>
                    <tr>
                      <td>{row?.[0]}</td>
                      <td>
                        <a
                          href={"/script-studio/script/" + row?.[0]}
                          className="script-link"
                        >
                          {row?.[1]}
                        </a>
                      </td>
                      <td>{row?.[2]}</td>
                      <td>{row?.[3]}</td>
                      <td>{row?.[4]}</td>
                    </tr>
                  </Fragment>
                ))
              : null}
          </tbody>
        </table>
      </div>
    </>
  );
}
