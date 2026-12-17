import { cookies } from "next/headers";
import Overview, { type Dashboard } from "./Overview";

export const dynamic = "force-dynamic";

export default async function DashboardPage() {
  const backend = process.env.FASTAPI_URL || "http://127.0.0.1:8000";
  let data: Dashboard | null = null;
  try {
    const response = await fetch(backend + "/api/v1/dashboard", {
      cache: "no-store",
      headers: {
        cookie:
          "mcstap_session=" +
          ((await cookies()).get("mcstap_session")?.value ?? ""),
      },
    });
    if (response.ok) data = await response.json();
  } catch {
    /* Keep navigation available when the service is offline. */
  }
  return <Overview data={data} />;
}
