import { cookies } from "next/headers";
import DataTable from "../../ui/DataTable";
export const metadata = { title: "Execution History" };

export default async function History() {
  const origin = process.env.FASTAPI_URL || "http://127.0.0.1:8000";
  const response = await fetch(origin + "/api/v1/executions", {
    cache: "no-store",
    headers: {
      cookie:
        "mcstap_session=" +
        ((await cookies()).get("mcstap_session")?.value ?? ""),
    },
  });
  if (!response.ok)
    return (
      <p role="alert">
        Execution history unavailable. Check the database connection.
      </p>
    );
  const rows: [number, string, string, string | null, number | null, string][] =
    await response.json();
  return (
    <>
      <div className="container my-4">
        <div className="d-flex justify-content-between align-items-center mb-4">
          <h2 className="h3 fw-bold text-dark mb-0">Execution History</h2>
        </div>

        <div className="card execution-card shadow-sm border-0">
          <div className="card-body p-0">
            <div className="table-responsive">
              <DataTable className="table table-hover align-middle mb-0">
                <thead className="table-light">
                  <tr>
                    <th scope="col">Execution ID</th>
                    <th scope="col">Test Case</th>
                    <th scope="col">Start Time</th>
                    <th scope="col">End Time</th>
                    <th scope="col" className="text-end">
                      Duration (s)
                    </th>
                    <th scope="col" className="text-center">
                      Status
                    </th>
                  </tr>
                </thead>
                <tbody>
                  {rows.length ? (
                    rows.map(([id, test, start, end, seconds, status]) => (
                      <tr key={id}>
                        <td>
                          <a href={"/executions/" + id}>{id}</a>
                        </td>
                        <td className="fw-medium">{test}</td>
                        <td className="text-nowrap">{start}</td>
                        <td className="text-nowrap">{end}</td>
                        <td className="text-end font-monospace">{seconds}</td>
                        <td className="text-center">
                          <span
                            className={
                              "status-badge status-" +
                              (status === "SUCCESS" || status === "FAILED"
                                ? status.toLowerCase()
                                : "default")
                            }
                          >
                            {status}
                          </span>
                        </td>
                      </tr>
                    ))
                  ) : (
                    <tr>
                      <td colSpan={6} className="text-center py-4 text-muted">
                        No execution history found.
                      </td>
                    </tr>
                  )}
                </tbody>
              </DataTable>
            </div>
          </div>
        </div>
      </div>
    </>
  );
}
