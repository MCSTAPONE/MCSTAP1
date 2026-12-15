import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../../lib/pageData";
export const getServerSideProps = pageData("/process-strategy/create");
export default function Page({ data, errorMessage }: PageProps) {
  const { flows, strategies } = data;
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
        <title>Create Process Strategy Mapping</title>
        <link rel="stylesheet" href="/static/css/create.css" />
      </Head>
      <div className="container">
        <div className="section-card">
          <h2 className="section-title">Create Process Strategy Mapping</h2>
          <form method="post" action="/process-strategy/create">
            <div className="grid-2">
              <div>
                <div className="form-row">
                  <label htmlFor="flow_id">Business Process</label>
                  <select id="flow_id" name="flow_id" required defaultValue="">
                    <option value="" disabled>
                      -- Select Business Process --
                    </option>
                    {(flows ?? []).length
                      ? (flows ?? []).map((flow: any, index: number) => (
                          <Fragment key={index}>
                            <option value={flow?.[0]}>
                              {flow?.[2]} - {flow?.[1]}
                            </option>
                          </Fragment>
                        ))
                      : null}
                  </select>
                </div>
              </div>
              <div>
                <div className="form-row">
                  <label htmlFor="strategy_id">Strategy</label>
                  <select
                    id="strategy_id"
                    name="strategy_id"
                    required
                    defaultValue=""
                  >
                    <option value="" disabled>
                      -- Select Strategy --
                    </option>
                    {(strategies ?? []).length
                      ? (strategies ?? []).map(
                          (strategy: any, index: number) => (
                            <Fragment key={index}>
                              <option value={strategy?.[0]}>
                                {strategy?.[0]} - {strategy?.[1]}
                              </option>
                            </Fragment>
                          ),
                        )
                      : null}
                  </select>
                </div>
              </div>
            </div>
            <div className="form-actions">
              <button type="submit" className="save-btn">
                Save Mapping
              </button>
              <a href="/process-strategy" className="back-btn">
                Back
              </a>
            </div>
          </form>
        </div>
      </div>
    </>
  );
}
