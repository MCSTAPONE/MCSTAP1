import DataTable from "../ui/DataTable";
import Head from "next/head";
import { Fragment } from "react";
import { pageData, type PageProps } from "../lib/pageData";
export const getServerSideProps = pageData("/coverage-matrix");
export default function Page({ data, errorMessage }: PageProps) {
  const {
    plan_coverage,
    readiness,
    risk_coverage,
    strategy_coverage,
    summary,
  } = data;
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
        <title>Coverage Matrix</title>
      </Head>
      <div className="container">
        <div className="header-row">
          <h2>Coverage Matrix</h2>
          <div className="header-actions">
            <a href="/dashboard" className="back-btn">
              Dashboard
            </a>
          </div>
        </div>
        <div className="section-card" style={{ marginBottom: "24px" }}>
          <div className="kpi-grid">
            <div className="kpi-card">
              <div className="kpi-title">Strategies</div>
              <div className="kpi-value">{summary?.strategies}</div>
            </div>
            <div className="kpi-card">
              <div className="kpi-title">Plans</div>
              <div className="kpi-value">{summary?.plans}</div>
            </div>
            <div className="kpi-card">
              <div className="kpi-title">Assigned Cases</div>
              <div className="kpi-value">{summary?.assigned_cases}</div>
            </div>
            <div className="kpi-card">
              <div className="kpi-title">Executed Cases</div>
              <div className="kpi-value">{summary?.executed_cases}</div>
            </div>
            <div className="kpi-card">
              <div className="kpi-title">Coverage</div>
              <div className="kpi-value">{summary?.coverage}%</div>
            </div>
            <div className="kpi-card">
              <div className="kpi-title">Release Status</div>
              <div className="kpi-status">
                {summary?.release_status == "READY" ? (
                  <>
                    <span className="badge-green">READY</span>
                  </>
                ) : summary?.release_status == "AMBER" ? (
                  <>
                    <span className="badge-amber">PARTIAL</span>
                  </>
                ) : (
                  <>
                    <span className="badge-red">NOT READY</span>
                  </>
                )}
              </div>
            </div>
          </div>
        </div>
        <div className="section-card">
          <h2 className="section-title">Coverage By Plan</h2>
          <DataTable className="objectives-table">
            <thead>
              <tr>
                <th style={{ width: "100px" }}>Plan ID</th>
                <th>Plan Name</th>
                <th style={{ width: "100px", textAlign: "center" }}>
                  Assigned
                </th>
                <th style={{ width: "100px", textAlign: "center" }}>
                  Executed
                </th>
                <th style={{ width: "120px", textAlign: "center" }}>
                  Coverage %
                </th>
                <th style={{ width: "120px", textAlign: "center" }}>Status</th>
              </tr>
            </thead>
            <tbody>
              {(plan_coverage ?? []).length ? (
                (plan_coverage ?? []).map((plan: any, index: number) => (
                  <Fragment key={index}>
                    <tr>
                      <td>
                        <strong>{plan?.plan_id}</strong>
                      </td>
                      <td>{plan?.plan_name}</td>
                      <td style={{ textAlign: "center" }}>{plan?.assigned}</td>
                      <td style={{ textAlign: "center" }}>{plan?.executed}</td>
                      <td style={{ textAlign: "center" }}>
                        <div className="progress-container">
                          <div
                            className={
                              "progress-bar " +
                              (plan?.coverage >= 80
                                ? "progress-green"
                                : plan?.coverage >= 50
                                  ? "progress-amber"
                                  : "progress-red")
                            }
                            style={{ width: plan?.coverage + "%" }}
                          ></div>
                        </div>
                        <strong>{plan?.coverage}%</strong>
                      </td>
                      <td style={{ textAlign: "center" }}>
                        <span
                          className={
                            "status-badge status-" + plan?.status?.toLowerCase()
                          }
                        >
                          {plan?.status}
                        </span>
                      </td>
                    </tr>
                  </Fragment>
                ))
              ) : (
                <>
                  <tr>
                    <td colSpan={6} className="empty-cell">
                      No plan coverage data available.
                    </td>
                  </tr>
                </>
              )}
            </tbody>
          </DataTable>
        </div>
        <div className="section-card">
          <h2 className="section-title">Coverage By Strategy</h2>
          <DataTable className="objectives-table">
            <thead>
              <tr>
                <th style={{ width: "110px" }}>Strategy ID</th>
                <th>Strategy Name</th>
                <th style={{ width: "80px", textAlign: "center" }}>Plans</th>
                <th style={{ width: "90px", textAlign: "center" }}>Assigned</th>
                <th style={{ width: "90px", textAlign: "center" }}>Executed</th>
                <th style={{ width: "110px", textAlign: "center" }}>
                  Coverage %
                </th>
                <th style={{ width: "110px", textAlign: "center" }}>Status</th>
              </tr>
            </thead>
            <tbody>
              {(strategy_coverage ?? []).length ? (
                (strategy_coverage ?? []).map(
                  (strategy: any, index: number) => (
                    <Fragment key={index}>
                      <tr>
                        <td>
                          <strong>{strategy?.strategy_id}</strong>
                        </td>
                        <td>{strategy?.strategy_name}</td>
                        <td style={{ textAlign: "center" }}>
                          {strategy?.plans}
                        </td>
                        <td style={{ textAlign: "center" }}>
                          {strategy?.assigned}
                        </td>
                        <td style={{ textAlign: "center" }}>
                          {strategy?.executed}
                        </td>
                        <td style={{ textAlign: "center" }}>
                          <div className="progress-container">
                            <div
                              className={
                                "progress-bar " +
                                (strategy?.coverage >= 80
                                  ? "progress-green"
                                  : strategy?.coverage >= 50
                                    ? "progress-amber"
                                    : "progress-red")
                              }
                              style={{ width: strategy?.coverage + "%" }}
                            ></div>
                          </div>
                          <strong>{strategy?.coverage}%</strong>
                        </td>
                        <td style={{ textAlign: "center" }}>
                          <span
                            className={
                              "status-badge status-" +
                              strategy?.status?.toLowerCase()
                            }
                          >
                            {strategy?.status}
                          </span>
                        </td>
                      </tr>
                    </Fragment>
                  ),
                )
              ) : (
                <>
                  <tr>
                    <td colSpan={7} className="empty-cell">
                      No strategy coverage data available.
                    </td>
                  </tr>
                </>
              )}
            </tbody>
          </DataTable>
        </div>
        <br />
        <div className="section-card">
          <h3>Risk Governance Matrix</h3>
          <DataTable>
            <thead>
              <tr>
                <th>Strategy</th>
                <th>Business Process</th>
                <th>Risk Score</th>
                <th>Risk Level</th>
                <th>Coverage</th>
                <th style={{ width: "110px", textAlign: "center" }}>Status</th>
              </tr>
            </thead>
            <tbody>
              {(risk_coverage ?? []).length
                ? (risk_coverage ?? []).map((risk: any, index: number) => (
                    <Fragment key={index}>
                      <tr>
                        <td>{risk?.strategy_id}</td>
                        <td>{risk?.business_process}</td>
                        <td>{risk?.risk_score}</td>
                        <td>{risk?.risk_level}</td>
                        <td>{risk?.coverage ?? 0}%</td>
                        <td className="text-center">{risk?.coverage_status}</td>
                      </tr>
                    </Fragment>
                  ))
                : null}
            </tbody>
          </DataTable>
        </div>
        <h2 id="readiness-title" className="section-title">
          Release Readiness Assessment
        </h2>
        <div className="kpi-grid">
          <article className="kpi-card">
            <h3 className="kpi-title">Overall Coverage</h3>
            <div className="kpi-value">{readiness?.coverage}%</div>
          </article>
          <article className="kpi-card">
            <h3 className="kpi-title">High Risks</h3>
            <div className="kpi-value">{readiness?.total_high_risks}</div>
          </article>
          <article className="kpi-card">
            <h3 className="kpi-title">Open Risks</h3>
            <div className="kpi-value">{readiness?.open_high_risks}</div>
          </article>
          <article className="kpi-card">
            <h3 className="kpi-title">Recommendation</h3>
            <div className="kpi-status">
              {readiness?.recommendation?.includes("READY FOR RELEASE") ? (
                <>
                  <span className="badge-green">READY</span>
                </>
              ) : readiness?.recommendation?.includes("PARTIAL") ? (
                <>
                  <span className="badge-amber">PARTIAL</span>
                </>
              ) : (
                <>
                  <span className="badge-red">NOT READY</span>
                </>
              )}
            </div>
          </article>
        </div>
      </div>
    </>
  );
}
