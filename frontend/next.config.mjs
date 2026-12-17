const backend = process.env.FASTAPI_URL || "http://127.0.0.1:8000"
export default {
  skipMiddlewareUrlNormalize: true,
  skipTrailingSlashRedirect: true,
  async rewrites() {
    return { fallback: [{ source: "/:path*", destination: backend + "/:path*" }] }
  }
}
