export const metadata = {title: "Reporting Center | MC STAP"}

export default function Page() {
  return <>
    <link rel="stylesheet" href="/static/css/pm.css" />


    <div className="header">
        <h1>Reporting Center</h1>

        <a href="/dashboard" className="back-btn">
            ← Dashboard
        </a>
    </div>

    <div className="section">

        <h2>Available Reports</h2>

        <div className="tiles">

            <a href="/reports/executions" className="tile-link">
                <div className="tile">

                    <div className="tile-title">
                        Execution Evidence
                    </div>

                    <div className="tile-desc">
                        Historical SAP test execution results and runtime context
                    </div>

                </div>
            </a>

        </div>

    </div>

  </>
}
