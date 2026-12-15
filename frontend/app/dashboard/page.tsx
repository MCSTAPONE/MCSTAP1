import ExecutionChart from "./ExecutionChart"

export const dynamic = "force-dynamic"

type Dashboard = {
  total_executions: number
  success_count: number
  failed_count: number
  running_count: number
  avg_runtime: number
  latest_execution: [number, string, string, number] | null
}

export default async function DashboardPage() {
  const backend = process.env.FASTAPI_URL || "http://127.0.0.1:8000"
  const response = await fetch(backend + "/api/v1/dashboard", { cache: "no-store" })

  const { total_executions, success_count, failed_count, running_count,
          avg_runtime, latest_execution } = response.ok ? await response.json() as Dashboard : {} as Partial<Dashboard>
  return <>
    <link rel="stylesheet" href="/static/css/dashboard.css" />


    <div className="header">
        <div className="header-left">
            <div className="product-title">MC STAP 1</div>
            <div className="product-subtitle">AI-Powered SAP Test Automation Platform</div>
        </div>

        <div className="header-right">
            <div className="ai-badge">🧠 AI-Powered</div>

            <div className="dropdown">
                <button className="menu-btn" type="button">☰ Menu</button>
                <div className="dropdown-content">
                    <a href="/login">Login</a>
                    <a href="/license">License</a>
                    <a href="/upgrade">Upgrade</a>
                    <a href="/about">About</a>
                    <a href="/logout">Log off</a>
                </div>
            </div>
        </div>
    </div>

    <div className="dashboard-layout">


        <div className="analytics-panel">
            <h3>Execution Analytics</h3>

            {!response.ok ? <p role="alert">Execution metrics unavailable. Check the PostgreSQL connection and reload.</p> : <>
            <div className="kpi-card">
                <span>Total Executions</span>
                <strong>{total_executions}</strong>
            </div>

            <div className="kpi-card success">
                <span>Successful</span>
                <strong>{success_count}</strong>
            </div>

            <div className="kpi-card failed">
                <span>Failed</span>
                <strong>{failed_count}</strong>
            </div>

            <div className="kpi-card running">
                <span>Running</span>
                <strong>{running_count}</strong>
            </div>

            <div className="kpi-card">
                <span>Average Runtime</span>
                <strong>{avg_runtime} sec</strong>
            </div>

            <div className="chart-container">
                <ExecutionChart success={success_count!} failed={failed_count!} running={running_count!} />
            </div>

            <div className="latest-execution">
                <h4>Latest Execution</h4>

                {latest_execution ? <>
                    <p><strong>Execution ID:</strong> {latest_execution[0]}</p>
                    <p><strong>Test Case:</strong> {latest_execution[1]}</p>
                    <p><strong>Status:</strong> <span className={"status-badge " + latest_execution[2].toLowerCase()}>{latest_execution[2]}</span></p>
                    <p><strong>Duration:</strong> {latest_execution[3]} sec</p>

                    <a href={"/executions/" + latest_execution[0]} className="view-execution-btn">
                        View Execution Details
                    </a>
                </> :
                    <p className="no-data">No execution history available.</p>
                }
            </div>
            </>}
        </div>


        <div className="container">


            <div className="section">
                <div className="section-title">Test Management</div>
                <div className="tiles-grid">
                    <a href="/test-strategy" className="tile">
                        <div className="tile-title">Test Strategy</div>
                        <div className="tile-desc">Test Strategy Management</div>
                    </a>

			  <a href="/coverage-matrix" className="tile">
                        <div className="tile-title">Coverage Matrix</div>
                        <div className="tile-desc">Coverage/Risk Matrix & Release Readiness</div>
                    </a>

                    <a href="/test-plan" className="tile">
                        <div className="tile-title">Test Plan Management</div>
                        <div className="tile-desc">Planning & Execution Scope</div>
                    </a>

			  <a href="/process-strategy" className="tile">
                        <div className="tile-title">Business Process Strategy</div>
                        <div className="tile-desc">Process Strategy Mapping & Governance</div>
                    </a>

			  <a href="/business-area-governance" className="tile">
                        <div className="tile-title">Business Area Governance</div>
                        <div className="tile-desc">Release Governance by business area</div>
                    </a>
                </div>
            </div>


            <div className="section">
                <div className="section-title">Test Suite</div>
                <div className="tiles-grid">
                    <a href="/script-studio" className="tile">
                        <div className="tile-title">Scripts Studio</div>
                        <div className="tile-desc">Asset Generator</div>
                    </a>

                    <a href="/flow-library" className="tile">
                        <div className="tile-title">Test Suite Preparation</div>
                        <div className="tile-desc">Flow Builder</div>
                    </a>

                    <a href="/test-cases" className="tile">
                        <div className="tile-title">Test Cases</div>
                        <div className="tile-desc">Business Validation</div>
                    </a>

                    <a href="/repository" className="tile">
                        <div className="tile-title">Test Repository</div>
                        <div className="tile-desc">Asset Inventory</div>
                    </a>

                    <a href="/ai-assistant" className="tile">
                        <div className="tile-title">AI Assistant</div>
                        <div className="tile-desc">ChatBot for Repository Assets, Business Processes, Test Strategy, Test Plans, Coverage, Dependencies, Automation Recommendations, Flow Construction, Asset Creation</div>
                    </a>

                    <a href="/tdc" className="tile">
                        <div className="tile-title">TDC</div>
                        <div className="tile-desc">Test Data Center</div>
                    </a>

                    <a href="/sdc" className="tile">
                        <div className="tile-title">SDC</div>
                        <div className="tile-desc">System Data Center</div>
                    </a>
                </div>
            </div>



            <div className="section">
                <div className="section-title">BW-BO</div>
                <div className="tiles-grid">
			  <a href="/bw_metadata_sync" className="tile">
                        <div className="tile-title">BW Metadata Synce</div>
                        <div className="tile-desc">BW-BO</div>
                    </a>

			  <a href="/bw_infoobjects" className="tile">
                        <div className="tile-title">BW InfoObjects Module</div>
                        <div className="tile-desc">BW-BO</div>
                    </a>

			  <a href="/bw_queries" className="tile">
                        <div className="tile-title">BW Queries Module</div>
                        <div className="tile-desc">BW-BO</div>
                    </a>

			  <a href="/bw_relationships" className="tile">
                        <div className="tile-title">BW/BO Relationship Service</div>
                        <div className="tile-desc">BW-BO</div>
                    </a>

			  <a href="/bw_physical_lineage" className="tile">
                        <div className="tile-title">BW Physical Lineage Explorer</div>
                        <div className="tile-desc">BW-BO</div>
                    </a>

			  <a href="/bw_repository_explorer" className="tile">
				<div className="tile-title">BW Repository Explorer</div>
				<div className="tile-desc">Physical BW Repository</div>
			  </a>



                </div>
            </div>


            <div className="section">
                <div className="section-title">Reporting</div>
                <div className="tiles-grid">


                    <a href="/reports" className="tile">
                        <div className="tile-title">Reporting</div>
                        <div className="tile-desc">Test Execution Results</div>
                    </a>

                    <a href="/executions" className="tile">
                        <div className="tile-title">Execution History</div>
                        <div className="tile-desc">Detail Test Reports</div>
                    </a>
                </div>
            </div>

        </div>

    </div>

      </>
}
