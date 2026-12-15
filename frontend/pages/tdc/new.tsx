import { pageData, type PageProps } from "../../lib/pageData";
export const getServerSideProps = pageData("/tdc/new");
import Head from "next/head";

export default function Page({ errorMessage }: PageProps) {
  if (errorMessage) return <p role="alert">{errorMessage}</p>;
  return (
    <>
      <Head>
        <title>Create TDC</title>
        <link rel="stylesheet" href="/static/css/tdc.css" />
      </Head>
      <div className="container">
        <h2>Create Test Data Container</h2>
        <form method="POST">
          <p>
            TDC Name
            <br />
            <input type="text" name="tdc_name" required />
          </p>
          <p>
            Business Object
            <br />
            <select name="business_object" required>
              <option value="">Select Business Object</option>
              <option value="COSTCENTER">COSTCENTER</option>
              <option value="WORKORDER">WORKORDER</option>
              <option value="SALESORDER">SALESORDER</option>
              <option value="PURCHASEORDER">PURCHASEORDER</option>
              <option value="MATERIAL">MATERIAL</option>
            </select>
          </p>
          <p>
            Description
            <br />
            <textarea name="description" rows={5} defaultValue=""></textarea>
          </p>
          <button type="submit">Save TDC</button>
        </form>
      </div>
    </>
  );
}
