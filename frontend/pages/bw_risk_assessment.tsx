import Head from "next/head";
import { pageData, type PageProps } from "../lib/pageData";

export const getServerSideProps = pageData("/bw_risk_assessment");

export default function RiskAssessment({ data, errorMessage }: PageProps) {
  const { objects, assessment, selected_object_id } = data;
  return (
    <>
      <Head>
        <title>BW Risk Assessment</title>
        <link rel="stylesheet" href="/static/css/list.css" />
      </Head>
      <main className="container">
        <div className="header-row">
          <h2>BW Risk Assessment</h2>
          <a className="back-btn" href="/dashboard">
            Dashboard
          </a>
        </div>
        {errorMessage ? (
          <p role="alert">{errorMessage}</p>
        ) : (
          <>
            <form method="get">
              <label htmlFor="object_id">BW Object</label>
              <select
                name="object_id"
                id="object_id"
                defaultValue={selected_object_id ?? ""}
                required
              >
                <option value="" disabled>
                  Select Object
                </option>
                {objects.map(
                  (object: { id: number; bw_object_name: string }) => (
                    <option key={object.id} value={object.id}>
                      {object.bw_object_name}
                    </option>
                  ),
                )}
              </select>
              <button className="create-btn">Assess risk</button>
            </form>
            {assessment && (
              <section className="section-card">
                <h3>{assessment.risk_level} risk</h3>
                <dl>
                  <dt>Risk score</dt>
                  <dd>{assessment.risk_score}</dd>
                  <dt>Dependencies</dt>
                  <dd>{assessment.dependency_count}</dd>
                  <dt>Processes</dt>
                  <dd>{assessment.process_count}</dd>
                </dl>
                <p>{assessment.recommendation}</p>
              </section>
            )}
          </>
        )}
      </main>
    </>
  );
}
