import { NextRequest, NextResponse } from "next/server";

// Preserve the loopback hostname so the browser keeps the same cookie scope.
function localRedirect(request: NextRequest, path: string) {
  const url = new URL(path, request.url);
  const host = request.headers.get("host");
  if (host && /^(localhost|127[.]0[.]0[.]1)(:[0-9]+)?$/.test(host)) {
    url.host = host;
  }
  return NextResponse.redirect(url, 303);
}

export async function middleware(request: NextRequest) {
  const path = request.nextUrl.pathname;
  if (["/health", "/login", "/auth/login", "/auth/logout"].includes(path))
    return NextResponse.next();
  const token = request.cookies.get("mcstap_session")?.value;
  if (token && /^[A-Za-z0-9_-]{43}$/.test(token)) {
    const backend = process.env.FASTAPI_URL || "http://127.0.0.1:8000";
    const check = await fetch(backend + "/auth/session", {
      headers: { cookie: "mcstap_session=" + token },
      cache: "no-store",
      redirect: "manual",
    }).catch(() => null);
    if (check?.ok) {
      if (path === "/")
        return localRedirect(request, "/dashboard");
      const response = NextResponse.next();
      response.headers.set("Cache-Control", "private, no-store");
      return response;
    }
  }
  if (
    path.startsWith("/api/") ||
    path === "/auth/session" ||
    request.method !== "GET"
  ) {
    return NextResponse.json({ detail: "Sign in required" }, { status: 401 });
  }
  return localRedirect(request, "/login");
}
export const config = {
  matcher: ["/((?!_next/static/|_next/image|favicon.ico).*)"],
};
