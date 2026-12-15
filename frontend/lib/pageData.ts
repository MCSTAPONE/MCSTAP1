import type { GetServerSideProps } from "next";

export type PageProps = {
  data: Record<string, any>;
  errorMessage?: string;
};

// Keep query strings and native form bodies intact, including repeated fields.
// Construct the destination from a fixed route, never from a client-supplied URL.
export function pageData(route: string): GetServerSideProps<PageProps> {
  return async ({ req, res, params, resolvedUrl }) => {
    const path = route.replace(/\{(\w+)\}/g, (_, key) => {
      const value = String(params?.[key] ?? "");
      if (!value || value === "." || value === "..")
        throw new Error("Invalid route parameter");
      return encodeURIComponent(value);
    });
    const target = new URL(
      path,
      process.env.FASTAPI_URL || "http://127.0.0.1:8000",
    );
    target.search = new URL(resolvedUrl, "http://localhost").search;
    const headers = new Headers({ accept: "application/vnd.mcstap.page+json" });
    for (const name of ["cookie", "authorization", "content-type"] as const) {
      const value = req.headers[name];
      if (value) headers.set(name, value);
    }
    res.setHeader("Cache-Control", "private, no-store");
    const chunks: Buffer[] = [];
    if (req.method === "POST") {
      for await (const chunk of req) chunks.push(Buffer.from(chunk));
    }
    const response = await fetch(target, {
      method: req.method === "HEAD" ? "GET" : req.method,
      headers,
      redirect: "manual",
      body:
        req.method === "POST"
          ? new Uint8Array(Buffer.concat(chunks))
          : undefined,
    });
    const cookies = response.headers.getSetCookie();
    if (cookies.length) res.setHeader("Set-Cookie", cookies);
    const location = response.headers.get("location");
    if (location) {
      const next = new URL(location, target);
      if (next.origin !== target.origin || next.pathname.startsWith("//"))
        throw new Error("Invalid redirect");
      return {
        redirect: {
          destination: next.pathname + next.search + next.hash,
          statusCode: response.status === 307 ? 307 : 303,
        },
      };
    }
    if (response.status === 404) return { notFound: true };
    if (
      !response.ok ||
      !response.headers
        .get("content-type")
        ?.startsWith("application/vnd.mcstap.page+json")
    ) {
      res.statusCode = response.ok ? 502 : response.status;
      const errorMessage =
        response.status === 422
          ? "Please check the submitted fields."
          : "This page is unavailable. Check FastAPI and its database connection.";
      return { props: { data: {}, errorMessage } };
    }
    return { props: { data: await response.json() } };
  };
}
