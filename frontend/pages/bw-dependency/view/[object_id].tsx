import DataTable from "../../../ui/DataTable";
import Head from "next/head";

import { pageData, type PageProps } from "../../../lib/pageData";
export const getServerSideProps = pageData("/bw-dependency/view/{object_id}");
export default function Page({ data, errorMessage }: PageProps) {
  const { item } = data;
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
        <title>BW Object Details</title>
      </Head>
      <div className="container">
        <div className="header-row">
          <h2>BW Object Details</h2>
          <a href="/bw-dependency" className="back-btn">
            Back
          </a>
        </div>
        <DataTable searchable={false} className="detail-table">
          <tbody>
            <tr>
              <th>ID</th>
              <td>{item?.id}</td>
            </tr>
            <tr>
              <th>BW Object Name</th>
              <td>{item?.bw_object_name}</td>
            </tr>
            <tr>
              <th>BW Object Type</th>
              <td>{item?.bw_object_type}</td>
            </tr>
            <tr>
              <th>Description</th>
              <td>{item?.description}</td>
            </tr>
            <tr>
              <th>Owner</th>
              <td>{item?.owner}</td>
            </tr>
            <tr>
              <th>Criticality</th>
              <td>{item?.criticality}</td>
            </tr>
            <tr>
              <th>Status</th>
              <td>{item?.status}</td>
            </tr>
            <tr>
              <th>Created By</th>
              <td>{item?.created_by}</td>
            </tr>
            <tr>
              <th>Created At</th>
              <td>{item?.created_at}</td>
            </tr>
          </tbody>
        </DataTable>
      </div>
    </>
  );
}
