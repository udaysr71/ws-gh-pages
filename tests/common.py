"""Shared by the tests: serves the repo on a free local port and opens it in Chrome.
Uses Playwright's own Chromium; set CHROME=/path/to/chrome to use another browser."""
import functools, http.server, os, threading
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
def serve(folder):
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(folder)))
    threading.Thread(target=srv.serve_forever,daemon=True).start()
    return f'http://localhost:{srv.server_address[1]}/'
BASE=serve(ROOT); URL=BASE+'src/index.html'
async def launch(p):
    exe=os.environ.get('CHROME') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None)
    return await p.chromium.launch(executable_path=exe)
NO_GUIDE="try{localStorage.setItem('worksheet-guide-seen','1')}catch(e){}"
async def uiset(pg,id,v): await pg.evaluate(f"window.__ui.set({id!r},{v!r})")
