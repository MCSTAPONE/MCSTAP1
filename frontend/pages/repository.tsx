import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/repository");
export default function Page({ data, errorMessage }: PageProps) {
  const { assets } = data;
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
        <title>Repository Assets</title>
        <link rel="stylesheet" href="/static/css/repository.css" />
      </Head>
      <div className="container">
        <h2>Repository Assets</h2>
        <table>
          <thead>
            <tr>
              <th>ID</th>
              <th>Asset Name</th>
              <th>Module</th>
              <th>Transaction</th>
              <th>Business Object</th>
              <th>Operation</th>
              <th>Status</th>
              <th>Action</th>
            </tr>
          </thead>
          <tbody>
            {(assets ?? []).length
              ? (assets ?? []).map((asset: any, index: number) => (
                  <Fragment key={index}>
                    <tr>
                      <td>{asset?.[0]}</td>
                      <td>{asset?.[1]}</td>
                      <td>{asset?.[2]}</td>
                      <td>
                        {typeof asset?.[3] === "object"
                          ? JSON.stringify(asset?.[3])
                          : asset?.[3]}
                      </td>
                      <td>{asset?.[4] || ""}</td>
                      <td>{asset?.[5] || ""}</td>
                      <td>{asset?.[6]}</td>
                      <td>
                        <a href={"/repository/edit/" + asset?.[0]}>Edit</a>
                      </td>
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
