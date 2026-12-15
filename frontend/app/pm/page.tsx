export const metadata = {title: "Plant Maintenance"}

export default function Page() {
  return <>
    <link rel="stylesheet" href="/static/css/pm.css" />


<div className="header">

    Plant Maintenance (PM)

</div>

<a href="/dashboard" className="back-btn">
    ← Dashboard
</a>

<div className="section">

    <h2>Maintenance Order Lifecycle</h2>

    <div className="tiles">

        <div className="tile">
            <div className="tile-title">IW31</div>
            <div className="tile-desc">
                Create Order
            </div>
        </div>

        <div className="tile">
            <div className="tile-title">IW32</div>
            <div className="tile-desc">
                Change Order
            </div>
        </div>

        <div className="tile">
            <div className="tile-title">IW33</div>
            <div className="tile-desc">
                Display Order
            </div>
        </div>

    </div>

</div>

<div className="section">

    <h2>Processing</h2>

    <div className="tiles">

        <div className="tile">
            <div className="tile-title">IW39</div>
            <div className="tile-desc">
                Display Orders
            </div>
        </div>

        <div className="tile">
            <div className="tile-title">IW40</div>
            <div className="tile-desc">
                Order Processing
            </div>
        </div>

        <div className="tile">
            <div className="tile-title">IW41</div>
            <div className="tile-desc">
                Confirmation
            </div>
        </div>

        <div className="tile">
            <div className="tile-title">IW23</div>
            <div className="tile-desc">
                Notification
            </div>
        </div>

    </div>

</div>

<div className="section">

    <h2>Purchasing</h2>

    <div className="tiles">

        <div className="tile">
            <div className="tile-title">ME51N</div>
            <div className="tile-desc">
                Purchase Requisition
            </div>
        </div>

    </div>

</div>

<div className="section">

    <h2>Execution Center</h2>

    <div className="tiles">

        <a href="pm/execution" className="tile-link">

            <div className="tile">

                <div className="tile-title">
                    Execute PM Lifecycle
                </div>

                <div className="tile-desc">
                    Full automated business process
                </div>

            </div>

        </a>

    </div>

</div>

  </>
}
