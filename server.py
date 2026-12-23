from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import json
from collections import defaultdict

ROOT = Path(__file__).parent
DATA = ROOT / "data" / "service-usage.json"

def load_rows():
    raw = json.loads(DATA.read_text(encoding="utf-8"))
    # Exact duplicate records are ingestion retries; keep one. Normalize service casing.
    seen, rows = set(), []
    for item in raw:
        row = dict(item)
        row["service"] = str(row.get("service", "")).strip().lower()
        key = (row.get("date"), row["service"])
        fingerprint = tuple(sorted(row.items()))
        if fingerprint in seen:
            continue
        seen.add(fingerprint)
        rows.append(row)
    return rows

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs): super().__init__(*args, directory=str(ROOT / "static"), **kwargs)
    def do_GET(self):
        if self.path.split("?", 1)[0] != "/api/usage": return super().do_GET()
        rows = load_rows()
        self.send_response(200); self.send_header("Content-Type", "application/json; charset=utf-8"); self.send_header("Cache-Control", "no-store"); self.end_headers()
        self.wfile.write(json.dumps({"rows": rows}).encode())

if __name__ == "__main__":
    print("Dashboard: http://localhost:8000")
    ThreadingHTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
