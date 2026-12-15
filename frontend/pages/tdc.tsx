import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/tdc");
export default function Page({ data, errorMessage }: PageProps) {
  const { tdcs } = data;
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
        <title>Test Data Containers</title>
        <link rel="stylesheet" href="/static/css/tdc.css" />
      </Head>
      <div className="header">
        <h1>Test Data Containers</h1>
        <a href="/dashboard" className="back-btn">
          ← Dashboard
        </a>
      </div>
      <div className="container">
        <a href="/tdc/new" className="btn-primary">
          + New TDC
        </a>
        <br />
        <br />
        <table>
          <tbody>
            <tr>
              <th>ID</th>
              <th>TDC Name</th>
              <th>Business Object</th>
              <th>Description</th>
              <th>Status</th>
            </tr>
            {(tdcs ?? []).length
              ? (tdcs ?? []).map((tdc: any, index: number) => (
                  <Fragment key={index}>
                    <tr>
                      <td>{tdc?.[0]}</td>
                      <td>
                        <a href={"/tdc/" + tdc?.[0]}>{tdc?.[1]}</a>
                      </td>
                      <td>{tdc?.[2]}</td>
                      <td>{tdc?.[3]}</td>
                      <td>{tdc?.[4]}</td>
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
