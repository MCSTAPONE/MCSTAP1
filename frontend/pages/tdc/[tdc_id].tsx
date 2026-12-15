import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../../lib/pageData";
export const getServerSideProps = pageData("/tdc/{tdc_id}");
export default function Page({ data, errorMessage }: PageProps) {
  const { tdc, values } = data;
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
        <title>TDC Details</title>
        <link rel="stylesheet" href="/static/css/tdc.css" />
      </Head>
      <div className="header">
        <h1>{tdc?.[1]}</h1>
      </div>
      <div className="container">
        <a href="javascript:history.back()" className="btn">
          ← Back
        </a>
        <br />
        <br />
        <div className="card">
          <h2>TDC Details</h2>
          <p>
            <strong>Business Object:</strong>
            {tdc?.[2]}
          </p>
          <p>
            <strong>Description:</strong>
            {tdc?.[3]}
          </p>
          <p>
            <strong>Status:</strong>
            {tdc?.[4]}
          </p>
        </div>
        <br />
        <div className="card">
          <h2>Add Parameter</h2>
          <form action={"/tdc/" + tdc?.[0] + "/add-value"} method="POST">
            <p>
              <label htmlFor="parameter_name">Parameter Name</label>
              <br />
              <input
                type="text"
                id="parameter_name"
                name="parameter_name"
                required
              />
            </p>
            <p>
              <label htmlFor="parameter_value">Parameter Value</label>
              <br />
              <input
                type="text"
                id="parameter_value"
                name="parameter_value"
                required
              />
            </p>
            <button type="submit" className="btn">
              Add Value
            </button>
          </form>
        </div>
        <br />
        <div className="card">
          <h2>Parameter Values</h2>
          <table>
            <tbody>
              <tr>
                <th>Parameter</th>
                <th>Value</th>
              </tr>
              {(values ?? []).length
                ? (values ?? []).map((value: any, index: number) => (
                    <Fragment key={index}>
                      <tr>
                        <td>{value?.[0]}</td>
                        <td>{value?.[1]}</td>
                      </tr>
                    </Fragment>
                  ))
                : null}
            </tbody>
          </table>
        </div>
      </div>
    </>
  );
}
