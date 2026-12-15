export const metadata = {title: "Execution Evidence | MC STAP"}

export default async function Page() {
  const origin = process.env.FASTAPI_URL || "http://127.0.0.1:8000"
  const response = await fetch(origin + "/api/v1/reports/executions", {cache: "no-store"})
  if (!response.ok) return <main><p role="alert">Execution reports unavailable. Check the database connection.</p><a href="/reports">Back to reports</a></main>
  type Row = [number, number, string, string, string, Record<string,unknown> | null,
              string, number | null, string, string, string, string, string, string]
  const rows: Row[] = await response.json()
  return <>
    <link rel="stylesheet" href="/static/css/execution_reports.css" />


    <div className="page-header">

        <div className="page-title">
            Execution Evidence
        </div>

        <a href="/reports" className="back-btn">
            ← Back to Reports
        </a>

    </div>

    <div className="card">

        <div className="table-responsive">

            <table>

                <thead>
                    <tr>
                        <th>Execution ID</th>
                        <th>Test Case</th>
                        <th>Title</th>
                        <th>Target System</th>
                        <th>Status</th>
                        <th>Runtime Object</th>
                        <th>Duration</th>
                        <th>Created At</th>
                        <th>Action</th>
                    </tr>
                </thead>

                <tbody>

                    {rows.map(row => (

                    <tr key={row[0]}>

                        <td>
                            {row[0]}
                        </td>

                        <td>
                            {row[2] || row[1]}
                        </td>

                        <td>
                            {row[3] || "-"}
                        </td>

                        <td>

                            {row[8] ? <>

                                <div className="system-box">

                                    <div className="system-name">
                                        {row[8]}
                                    </div>

                                    <div>
                                        System:
                                        {row[10] || row[13] || "-"}
                                    </div>

                                    <div>
                                        Client:
                                        {row[11] || "-"}
                                    </div>

                                    <div>
                                        Language:
                                        {row[12] || "-"}
                                    </div>

                                    <span className="environment-badge">
                                        {row[9] || "-"}
                                    </span>

                                </div>

                            </> : <>

                                <span className="legacy-evidence">
                                    Pre-SDC evidence
                                </span>

                            </>}

                        </td>

                        <td>

                            {row[4] == "SUCCESS" ? <>

                                <span className="status-success">
                                    ✅ SUCCESS
                                </span>

                            </> : <>

                                {row[4]}

                            </>}

                        </td>

                        <td>

                            {row[5] ? <>

                                <div className="runtime-box">

                                    {Object.entries(row[5]).map(([key,value]) => (

                                        <div key={key}>
                                            {key} = {String(value)}
                                        </div>

                                    ))}

                                </div>

                            </> : <>

                                <span className="empty-text">
                                    -
                                </span>

                            </>}

                        </td>

                        <td>

                            {row[7] != null ? <>

                                <span className="duration-badge">
                                    {row[7]} sec
                                </span>

                            </> : <>

                                <span className="empty-text">
                                    -
                                </span>

                            </>}

                        </td>

                        <td>
                            {row[6]}
                        </td>

                        <td>
					<a href={"/reports/executions/" + row[0]} className="view-link">
					    View
					</a>
				</td>

                    </tr>

                    ))}

                </tbody>

            </table>

        </div>

    </div>

  </>
}
