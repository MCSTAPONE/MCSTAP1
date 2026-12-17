import DataTable from "../ui/DataTable";
import Head from "next/head";
import { useState, useEffect } from "react";

type Container = {
  sdc_id: number;
  sdc_name: string;
  environment: string;
  sap_logon_entry: string;
  sap_system_id: string | null;
  client: string;
  language: string;
  status: "Active" | "Inactive";
  description: string | null;
};

async function request(path: string, method = "GET", body?: object) {
  const response = await fetch("/api/sdc" + path, {
    method,
    cache: "no-store",
    headers: { "Content-Type": "application/json" },
    body: body ? JSON.stringify(body) : undefined,
  });
  const result = await response.json();
  if (!response.ok)
    throw new Error(
      typeof result.detail === "string"
        ? result.detail
        : "Check the system data and try again.",
    );
  return result;
}

export default function Page() {
  const [items, setItems] = useState<Container[]>([]);
  const [editing, setEditing] = useState<Container | null>(null);
  const [query, setQuery] = useState("");
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);
  const [busy, setBusy] = useState(false);
  const [revision, setRevision] = useState(0);
  const visible = items.filter((item) =>
    Object.values(item)
      .join(" ")
      .toLowerCase()
      .includes(query.trim().toLowerCase()),
  );
  useEffect(() => {
    let cancelled = false;
    setLoading(true);
    request("")
      .then((data) => {
        if (!cancelled) setItems(data.items);
      })
      .catch(() => {
        if (!cancelled) setError("Unable to load System Data Containers.");
      })
      .finally(() => {
        if (!cancelled) setLoading(false);
      });
    return () => {
      cancelled = true;
    };
  }, [revision]);
  async function commit(
    path: string,
    method: string,
    success: string,
    body?: object,
  ) {
    if (busy) return;
    setBusy(true);
    setError("");
    setMessage("");
    try {
      await request(path, method, body);
      setMessage(success);
      setEditing(null);
      setRevision((value) => value + 1);
    } catch (e) {
      setError(e instanceof Error ? e.message : "Unable to save changes.");
    } finally {
      setBusy(false);
      window.scrollTo({ top: 0, behavior: "smooth" });
    }
  }
  function submit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const payload = Object.fromEntries(
      Array.from(new FormData(event.currentTarget), ([key, value]) => [
        key,
        String(value).trim() || null,
      ]),
    );
    commit(
      editing ? "/" + editing.sdc_id : "",
      editing ? "PUT" : "POST",
      editing ? "SDC updated successfully." : "SDC created successfully.",
      payload,
    );
  }

  return (
    <>
      <Head>
        <title>System Data Containers | MC STAP</title>
      </Head>
      <header className="page-header">
        <div>
          <h1 className="page-title">System Data Containers</h1>
          <p className="page-subtitle">
            Manage SAP target systems, environments, clients and login-language
            configuration.
          </p>
        </div>
        <a href="/dashboard" className="back-btn">
          ← Dashboard
        </a>
      </header>
      <main className="main-container">
        <div
          id="pageMessage"
          role="status"
          className={
            error
              ? "message message-error"
              : message
                ? "message message-success"
                : "message"
          }
        >
          {error || message}
        </div>
        <section className="card">
          <h2 className="card-title">Create New SDC</h2>
          <form
            id="sdcForm"
            key={String(editing?.sdc_id) + "-" + revision}
            onSubmit={submit}
            onReset={() => setEditing(null)}
          >
            <div className="form-grid">
              <div className="form-group">
                <label htmlFor="sdcName">SDC Name *</label>
                <input
                  type="text"
                  id="sdcName"
                  name="sdc_name"
                  defaultValue={editing?.sdc_name ?? ""}
                  placeholder="SDC_S4Q_QA_400"
                  maxLength={100}
                  required
                />
                <div className="form-note">
                  Recommended format: SDC_SYSTEM_ENVIRONMENT_CLIENT
                </div>
              </div>
              <div className="form-group">
                <label htmlFor="environment">Environment *</label>
                <select
                  id="environment"
                  name="environment"
                  defaultValue={editing?.environment ?? ""}
                  required
                >
                  <option value="">Select Environment</option>
                  <option value="DEV">DEV</option>
                  <option value="QA">QA</option>
                  <option value="UAT">UAT</option>
                  <option value="PREPROD">PREPROD</option>
                  <option value="PROD">PROD</option>
                  <option value="SANDBOX">SANDBOX</option>
                </select>
              </div>
              <div className="form-group">
                <label htmlFor="sapLogonEntry">SAP Logon Entry *</label>
                <input
                  type="text"
                  id="sapLogonEntry"
                  name="sap_logon_entry"
                  defaultValue={editing?.sap_logon_entry ?? ""}
                  placeholder="S4Q"
                  maxLength={100}
                  required
                />
                <div className="form-note">
                  Exact connection name displayed in SAP Logon.
                </div>
              </div>
              <div className="form-group">
                <label htmlFor="sapSystemId">SAP System ID</label>
                <input
                  type="text"
                  id="sapSystemId"
                  name="sap_system_id"
                  defaultValue={editing?.sap_system_id ?? ""}
                  placeholder="S4Q"
                  maxLength={20}
                />
              </div>
              <div className="form-group">
                <label htmlFor="client">SAP Client *</label>
                <input
                  type="text"
                  id="client"
                  name="client"
                  defaultValue={editing?.client ?? ""}
                  placeholder="400"
                  maxLength={10}
                  inputMode="numeric"
                  required
                />
              </div>
              <div className="form-group">
                <label htmlFor="language">Language *</label>
                <input
                  type="text"
                  id="language"
                  name="language"
                  defaultValue={editing?.language ?? "EN"}
                  maxLength={10}
                  required
                />
              </div>
              <div className="form-group">
                <label htmlFor="status">Status *</label>
                <select
                  id="status"
                  name="status"
                  defaultValue={editing?.status ?? "Active"}
                  required
                >
                  <option value="Active">Active</option>
                  <option value="Inactive">Inactive</option>
                </select>
              </div>
              <div className="form-group full-width">
                <label htmlFor="description">Description</label>
                <textarea
                  id="description"
                  name="description"
                  defaultValue={editing?.description ?? ""}
                  placeholder="Describe the SAP system and intended testing purpose."
                ></textarea>
              </div>
            </div>
            <div className="security-note">
              SDC stores system-selection metadata only. Do not enter SAP
              usernames, passwords, Windows passwords or access tokens.
            </div>
            <div className="form-actions">
              <button
                type="submit"
                id="saveButton"
                disabled={busy}
                className="btn btn-primary"
              >
                {editing ? "Update SDC" : "Save SDC"}
              </button>
              <button type="reset" className="btn btn-secondary">
                Reset
              </button>
            </div>
          </form>
        </section>
        <section className="card">
          <div className="table-toolbar">
            <h2 className="card-title">Available System Data Containers</h2>
            <div>
              <input
                type="text"
                id="searchInput"
                onChange={(e) => setQuery(e.target.value)}
                className="search-input"
                placeholder="Search SDCs..."
              />
              <button
                type="button"
                id="refreshButton"
                disabled={busy || loading}
                onClick={() => {
                  setError("");
                  setMessage("");
                  setRevision((v) => v + 1);
                }}
                className="btn btn-secondary"
              >
                Refresh
              </button>
            </div>
          </div>
          <div className="table-responsive">
            <DataTable searchable={false}>
              <thead>
                <tr>
                  <th>ID</th>
                  <th>SDC Name</th>
                  <th>Environment</th>
                  <th>SAP Logon Entry</th>
                  <th>System ID</th>
                  <th>Client</th>
                  <th>Language</th>
                  <th>Description</th>
                  <th>Status</th>
                  <th>Action</th>
                </tr>
              </thead>
              <tbody id="sdcTableBody">
                {loading || !visible.length ? (
                  <tr>
                    <td colSpan={10} className="empty-row">
                      {loading
                        ? "Loading System Data Containers..."
                        : "No System Data Containers found."}
                    </td>
                  </tr>
                ) : (
                  visible.map((item) => {
                    const active = item.status === "Active";
                    const next = active ? "Inactive" : "Active";
                    const action = active ? "Deactivate" : "Activate";
                    return (
                      <tr key={item.sdc_id}>
                        <td>{item.sdc_id}</td>
                        <td>
                          <strong>{item.sdc_name}</strong>
                        </td>
                        <td>
                          <span className="environment-badge">
                            {item.environment}
                          </span>
                        </td>
                        <td className="system-value">{item.sap_logon_entry}</td>
                        <td className="system-value">
                          {item.sap_system_id || "-"}
                        </td>
                        <td className="system-value">{item.client}</td>
                        <td>{item.language}</td>
                        <td className="description-cell">
                          {item.description || "-"}
                        </td>
                        <td>
                          <span
                            className={
                              "status-badge " +
                              (active ? "status-active" : "status-inactive")
                            }
                          >
                            {item.status}
                          </span>
                        </td>
                        <td>
                          <button
                            className="btn btn-primary edit-sdc-btn"
                            disabled={busy || active}
                            onClick={() => {
                              setEditing(item);
                              setError("");
                              setMessage("");
                              window.scrollTo({ top: 0, behavior: "smooth" });
                            }}
                          >
                            Edit
                          </button>
                          <button
                            className="btn btn-danger delete-sdc-btn"
                            disabled={busy || active}
                            onClick={() => {
                              if (confirm("Delete " + item.sdc_name + "?"))
                                commit(
                                  "/" + item.sdc_id,
                                  "DELETE",
                                  "SDC deleted.",
                                );
                            }}
                          >
                            Delete
                          </button>
                          <button
                            className={
                              "btn " + (active ? "btn-warning" : "btn-success")
                            }
                            disabled={busy}
                            onClick={() => {
                              if (confirm(action + " " + item.sdc_name + "?"))
                                commit(
                                  "/" + item.sdc_id + "/status",
                                  "PUT",
                                  "Status updated.",
                                  { status: next },
                                );
                            }}
                          >
                            {action}
                          </button>
                        </td>
                      </tr>
                    );
                  })
                )}
              </tbody>
            </DataTable>
          </div>
        </section>
      </main>
    </>
  );
}
