import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../../lib/pageData";
export const getServerSideProps = pageData("/flow-library/{flow_id}");
export default function Page({ data, errorMessage }: PageProps) {
  const { flow, steps } = data;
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
        <title>Flow Details</title>
        <link rel="stylesheet" href="/static/css/pm.css" />
      </Head>
      <div className="header">
        <h1>Flow Details</h1>
      </div>
      <div className="container">
        <a href="/flow-library" className="back-btn">
          ← Back
        </a>
        <br />
        <br />
        <a
          href={"/flow-library/" + flow?.[0] + "/flow_add-step"}
          className="back-btn"
        >
          + Add Step
        </a>
        <a
          href={"/flow-library/" + flow?.[0] + "/execute"}
          className="back-btn"
        >
          Execute
        </a>
        <div className="card">
          <h2>{flow?.[1]}</h2>
          <p>
            <strong>Description:</strong>
          </p>
          <pre>{flow?.[2]}</pre>
          <p>
            <strong>Module:</strong>
            {flow?.[3]}
          </p>
          <p>
            <strong>Status:</strong>
            {flow?.[4]}
          </p>
        </div>
        <br />
        <div className="card">
          <h2>Business Steps</h2>
          {!steps?.length ? (
            <>
              <p>No Steps Defined</p>
            </>
          ) : (
            <>
              {(steps ?? []).length
                ? (steps ?? []).map((step: any, index: number) => (
                    <Fragment key={index}>
                      <div className="step-card">
                        <h3>Step {step?.[1]}</h3>
                        <p>
                          <strong>Asset:</strong>
                          {step?.[2]}
                        </p>
                        <p>
                          <strong>Business Object:</strong>
                          {step?.[3]}
                        </p>
                        <p>
                          <strong>Operation:</strong>
                          {step?.[4]}
                        </p>
                        <p>
                          <strong>Description:</strong>
                          {step?.[5]}
                        </p>
                        <div className="button-row">
                          <a
                            href={"/flow-step/edit/" + step?.[0]}
                            className="back-btn"
                          >
                            ✏️ Edit
                          </a>
                          <a
                            href={"/flow-step/delete/" + step?.[0]}
                            className="back-btn"
                            onClick={(e) => {
                              if (!window.confirm("Delete this step?"))
                                e.preventDefault();
                            }}
                          >
                            🗑 Delete
                          </a>
                        </div>
                      </div>
                      <br />
                    </Fragment>
                  ))
                : null}
            </>
          )}
          <br />
        </div>
      </div>
    </>
  );
}
