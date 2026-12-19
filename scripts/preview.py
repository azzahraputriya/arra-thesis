#!/usr/bin/env python3
"""Show the thesis PDF in a browser and rebuild it whenever a source changes.

Usage: python3 scripts/preview.py [--port 8765]   (or `make preview`)

Open http://127.0.0.1:8765/ to read build/main.pdf. The page reloads the PDF
by itself after each successful rebuild. When a build fails, the last good PDF
stays on screen under a red bar that says what broke, so whoever reads it can
ask an agent to fix it without knowing LaTeX.

A build is the same as `make`: scripts/lint.py first, then tectonic. Only the
Python standard library is used, like the other scripts here.
"""
import argparse
import html
import json
import os
import shutil
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
PDF = BUILD / "main.pdf"
WATCHED = (ROOT / "thesis", ROOT / "template")
WATCHED_EXTS = {".tex", ".bib", ".cls", ".bst", ".sty", ".pdf", ".png", ".jpg", ".jpeg"}
POLL_SECONDS = 1.0
QUIET_SECONDS = 2.0  # wait for edits to settle, so one agent edit = one rebuild

state_lock = threading.Lock()
state = {"version": 0, "building": False, "ok": True, "error": "", "built_at": ""}


def find_tectonic():
    """tectonic from PATH, or where the Windows installer puts it."""
    found = shutil.which("tectonic")
    if found:
        return found
    local = os.environ.get("LOCALAPPDATA")
    if local:
        candidate = Path(local) / "Programs" / "tectonic" / "tectonic.exe"
        if candidate.exists():
            return str(candidate)
    return None


def snapshot():
    """Modification times of every watched source file."""
    times = {}
    for folder in WATCHED:
        for path in folder.rglob("*"):
            if path.suffix.lower() in WATCHED_EXTS and path.is_file():
                try:
                    times[str(path)] = path.stat().st_mtime
                except OSError:
                    pass  # deleted between listing and stat
    return times


def run(cmd):
    """Run a command in the repo root; return (ok, combined output)."""
    try:
        done = subprocess.run(
            cmd, cwd=ROOT, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=600,
        )
    except (OSError, subprocess.TimeoutExpired) as err:
        return False, str(err)
    return done.returncode == 0, (done.stdout + done.stderr).strip()


def build():
    with state_lock:
        state["building"] = True
    print(time.strftime("%H:%M:%S"), "building...", flush=True)

    ok, out = run([sys.executable, "scripts/lint.py"])
    if not ok:
        finish(False, "Aturan penulisan dilanggar (scripts/lint.py):\n" + out)
        return
    tectonic = find_tectonic()
    if not tectonic:
        finish(False, "tectonic tidak ditemukan. Lihat README, bagian Building the PDF.")
        return
    BUILD.mkdir(exist_ok=True)
    ok, out = run([tectonic, "-Z", "search-path=template", "--outdir", "build", "thesis/main.tex"])
    if not ok:
        errors = [line for line in out.splitlines() if line.startswith("error")]
        finish(False, "LaTeX gagal dikompilasi:\n" + "\n".join(errors or out.splitlines()[-15:]))
        return
    finish(True, "")


def finish(ok, error):
    with state_lock:
        state["building"] = False
        state["ok"] = ok
        state["error"] = error
        if ok:
            state["version"] += 1
            state["built_at"] = time.strftime("%H:%M:%S")
    print(time.strftime("%H:%M:%S"), "ok" if ok else "FAILED\n" + error, flush=True)


def watch():
    """Rebuild once at start, then after each burst of changes settles."""
    seen = snapshot()
    build()
    changed_at = None
    while True:
        time.sleep(POLL_SECONDS)
        now = snapshot()
        if now != seen:
            seen = now
            changed_at = time.monotonic()
        elif changed_at and time.monotonic() - changed_at >= QUIET_SECONDS:
            changed_at = None
            build()


PAGE = """<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><title>Tugas Akhir (pratinjau)</title>
<style>
  html, body { margin: 0; height: 100%; font: 14px system-ui, sans-serif; }
  body { display: flex; flex-direction: column; }
  #bar { padding: 6px 12px; background: #eee; color: #333; }
  #bar.building { background: #fff4cc; }
  #bar.failed { background: #c62828; color: #fff; white-space: pre-wrap; max-height: 40vh; overflow: auto; }
  iframe { flex: 1; border: 0; width: 100%; }
</style></head>
<body>
<div id="bar">Memuat...</div>
<iframe id="pdf" title="PDF tugas akhir"></iframe>
<script>
let shown = -1;
async function tick() {
  try {
    const s = await (await fetch("/status", {cache: "no-store"})).json();
    const bar = document.getElementById("bar");
    if (s.version !== shown && s.version > 0) {
      shown = s.version;
      document.getElementById("pdf").src = "/main.pdf?v=" + s.version;
    }
    if (s.building) {
      bar.className = "building"; bar.textContent = "Sedang membuat ulang PDF...";
    } else if (!s.ok) {
      bar.className = "failed";
      bar.textContent = "PDF terbaru gagal dibuat; yang tampil adalah versi terakhir yang berhasil. "
        + "Minta agen memperbaikinya.\\n\\n" + s.error;
    } else {
      bar.className = ""; bar.textContent = "PDF diperbarui pukul " + s.built_at + " WIB";
    }
  } catch (e) {
    document.getElementById("bar").textContent = "Server pratinjau berhenti. Jalankan lagi tombol Lihat PDF.";
  }
}
tick(); setInterval(tick, 1500);
</script></body></html>
"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path == "/":
            self.send(200, "text/html; charset=utf-8", PAGE.encode("utf-8"))
        elif path == "/status":
            with state_lock:
                body = json.dumps(state).encode("utf-8")
            self.send(200, "application/json", body)
        elif path == "/main.pdf":
            try:
                data = PDF.read_bytes()
            except OSError:
                self.send(404, "text/plain; charset=utf-8", "Belum ada PDF.".encode("utf-8"))
                return
            self.send(200, "application/pdf", data)
        else:
            self.send(404, "text/plain; charset=utf-8", html.escape(path).encode("utf-8"))

    def send(self, code, kind, body):
        self.send_response(code)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass  # keep the terminal for build results only


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--port", type=int, default=int(os.environ.get("PREVIEW_PORT", "8765")))
    args = parser.parse_args()
    try:
        server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    except OSError:
        print(f"Port {args.port} is in use: the preview is probably already running at "
              f"http://127.0.0.1:{args.port}/")
        return
    threading.Thread(target=watch, daemon=True).start()
    print(f"Preview at http://127.0.0.1:{args.port}/ (Ctrl+C to stop)", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
