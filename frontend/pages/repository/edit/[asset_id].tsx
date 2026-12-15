import Head from "next/head";

import { pageData, type PageProps } from "../../../lib/pageData";
export const getServerSideProps = pageData("/repository/edit/{asset_id}");
export default function Page({ data, errorMessage }: PageProps) {
  const { asset } = data;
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
        <title>Edit Repository Asset</title>
        <link rel="stylesheet" href="/static/css/repository.css" />
      </Head>
      <div className="container">
        <h2>Edit Asset</h2>
        <form
          action={"/repository/update/" + asset?.[0]}
          method="POST"
          className="edit-form"
        >
          <p>
            Asset Name
            <br />
            <input
              type="text"
              name="asset_name"
              defaultValue={asset?.[1]}
              required
            />
          </p>
          <p>
            Module
            <br />
            <input
              type="text"
              name="module"
              defaultValue={asset?.[2]}
              required
            />
          </p>
          <p>
            Transaction
            <br />
            <input
              type="text"
              name="transaction_code"
              defaultValue={
                typeof asset?.[3] === "object"
                  ? JSON.stringify(asset?.[3])
                  : asset?.[3]
              }
              required
            />
          </p>
          <p>
            Business Object
            <br />
            <select name="business_object" defaultValue={asset?.[4]}>
              <option value="COSTCENTER">COSTCENTER</option>
              <option value="WORKORDER">WORKORDER</option>
              <option value="SALESORDER">SALESORDER</option>
              <option value="PURCHASEORDER">PURCHASEORDER</option>
              <option value="MATERIAL">MATERIAL</option>
            </select>
          </p>
          <p>
            Operation
            <br />
            <select name="operation" defaultValue={asset?.[5]}>
              <option value="CREATE">CREATE</option>
              <option value="CHANGE">CHANGE</option>
              <option value="DISPLAY">DISPLAY</option>
              <option value="DELETE">DELETE</option>
              <option value="LIST">LIST</option>
            </select>
          </p>
          <p>
            Description
            <br />
            <textarea
              name="description"
              rows={5}
              cols={80}
              defaultValue={asset?.[6] || ""}
            ></textarea>
          </p>
          <p>
            Asset Script
            <br />
            <textarea
              name="asset_script"
              rows={20}
              cols={120}
              defaultValue={asset?.[7] || ""}
            ></textarea>
          </p>
          <div
            className="form-actions"
            style={{
              display: "flex",
              justifyContent: "flex-end",
              width: "100%",
              maxWidth: "960px",
              marginTop: "20px",
            }}
          >
            <button type="submit" className="btn-save">
              Save
            </button>
          </div>
        </form>
      </div>
    </>
  );
}
