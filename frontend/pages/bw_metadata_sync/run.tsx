import { pageData } from "../../lib/pageData";
export { default } from "../bw_metadata_sync";
export const getServerSideProps = pageData("/bw_metadata_sync/run");
