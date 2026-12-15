import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../../lib/pageData";
export const getServerSideProps = pageData("/test-plan/create");
export default function Page({ data, errorMessage }: PageProps) {
  const { strategies } = data;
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
        <title>Create Test Plan</title>
        <link rel="stylesheet" href="/static/css/create.css" />
      </Head>
      <div className="container">
        <div className="section-card">
          <h2 className="section-title">Create Test Plan</h2>
          <form method="post" action="/test-plan/create">
            <div className="grid-2">
              <div>
                <div className="form-row">
                  <label htmlFor="plan_id">Plan ID</label>
                  <input
                    type="text"
                    id="plan_id"
                    name="plan_id"
                    placeholder="e.g. TP0001"
                    required
                  />
                </div>
                <div className="form-row">
                  <label htmlFor="plan_name">Plan Name</label>
                  <input
                    type="text"
                    id="plan_name"
                    name="plan_name"
                    placeholder="Enter plan name"
                    required
                  />
                </div>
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
                <div className="form-row">
                  <label htmlFor="cycle_name">Cycle Name</label>
                  <input
                    type="text"
                    id="cycle_name"
                    name="cycle_name"
                    placeholder="e.g. Cycle 1 / Sprint 10"
                    required
                  />
                </div>
              </div>
              <div>
                <div className="form-row">
                  <label htmlFor="start_date">Start Date</label>
                  <input type="date" id="start_date" name="start_date" />
                </div>
                <div className="form-row">
                  <label htmlFor="end_date">End Date</label>
                  <input type="date" id="end_date" name="end_date" />
                </div>
                <div className="form-row">
                  <label htmlFor="status">Status</label>
                  <select id="status" name="status">
                    <option value="DRAFT">DRAFT</option>
                    <option value="OPEN">OPEN</option>
                    <option value="CLOSED">CLOSED</option>
                  </select>
                </div>
              </div>
            </div>
            <div className="form-actions">
              <button type="submit" className="save-btn">
                Save Plan
              </button>
              <a href="/test-plan" className="cancel-btn">
                Back
              </a>
            </div>
          </form>
        </div>
      </div>
    </>
  );
}
