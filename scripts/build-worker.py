"""Bundle public/ into one self-contained Worker script (dist/worker.js)."""
import base64, json, mimetypes, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
pub = root / "public"
mimetypes.add_type("application/manifest+json", ".webmanifest")
mimetypes.add_type("image/x-icon", ".ico")
files = {}
for p in sorted(pub.rglob("*")):
    if p.is_file():
        rel = "/" + p.relative_to(pub).as_posix()
        ctype = mimetypes.guess_type(p.name)[0] or "application/octet-stream"
        if ctype.startswith("text/") or ctype in ("application/javascript", "application/manifest+json", "image/svg+xml"):
            ctype += "; charset=utf-8"
        files[rel] = {"t": ctype, "b": base64.b64encode(p.read_bytes()).decode()}
js = """const FILES = %s;
const cache = {};
function body(path) {
  if (!cache[path]) cache[path] = Uint8Array.from(atob(FILES[path].b), c => c.charCodeAt(0));
  return cache[path];
}
export default {
  async fetch(request) {
    const url = new URL(request.url);
    if (url.hostname === "www.hempbuildingventures.com") {
      url.hostname = "hempbuildingventures.com";
      return Response.redirect(url.toString(), 301);
    }
    let path = url.pathname;
    if (path.endsWith("/")) path += "index.html";
    if (!FILES[path] && FILES[path + ".html"]) path += ".html";
    const found = !!FILES[path];
    if (!found) path = "/404.html";
    const isHtml = FILES[path].t.startsWith("text/html");
    return new Response(request.method === "HEAD" ? null : body(path), {
      status: found ? 200 : 404,
      headers: {
        "content-type": FILES[path].t,
        "cache-control": isHtml ? "public, max-age=300" : "public, max-age=86400",
        "x-content-type-options": "nosniff",
        "referrer-policy": "strict-origin-when-cross-origin",
      },
    });
  },
};
""" % json.dumps(files)
out = root / "dist"; out.mkdir(exist_ok=True)
(out / "worker.js").write_text(js)
print(f"wrote dist/worker.js ({len(js)//1024} KB, {len(files)} files)")
