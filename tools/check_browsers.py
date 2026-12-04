#!/usr/bin/env python3
# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Check the main pages in Firefox and in WebKit (the engine Safari uses).

Not part of `make check`: it needs Selenium, a browser and its WebDriver. It
serves the repository on a local port, adds a small error catcher to the top of
every HTML page it serves, and checks for each page, browser and width:

- no JavaScript error or unhandled promise rejection;
- no horizontal overflow;
- the page's own content has rendered (the diagnostic's report, the hub's
  "for your gaps" view, the directory's items, the browser tools' forms).

Usage:
    python3 tools/check_browsers.py                     # firefox and webkit
    python3 tools/check_browsers.py --browsers firefox  # one browser
    python3 tools/check_browsers.py --json results.json # also write the results

Firefox needs `firefox` and `geckodriver` on PATH. WebKit needs
`WebKitWebDriver` (Debian/Ubuntu package webkit2gtk-driver) and a display, for
example under `xvfb-run`. WebKitGTK shares its engine with Safari but is not
Safari: a pass here is evidence, not proof, of how Safari on macOS or iOS behaves.
"""
import argparse
import functools
import http.server
import json
import os
import sys
import threading
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CATCHER = (b"<script>window.__errs=[];"
           b"addEventListener('error',function(e){__errs.push(String(e.message)+' @ '+(e.filename||'')+':'+(e.lineno||''))});"
           b"addEventListener('unhandledrejection',function(e){__errs.push('unhandled rejection: '+e.reason)});</script>")

WIDTHS = [(1280, 900), (390, 844)]

# path, a JavaScript expression that is truthy once the page's own content has rendered, and what it means
PAGES = [
    ("index.html", "document.querySelectorAll('main a').length > 20", "Arabic landing page links"),
    ("index.en.html", "document.querySelectorAll('main a').length > 20", "English landing page links"),
    ("diagnostic.html", "__flow_diag()", "a sample scenario produces a report that links to the hub"),
    ("diagnostic.en.html", "__flow_diag()", "a sample scenario produces a report that links to the hub"),
    ("hub.html#gaps=P1,C2&stage=idea", "__flow_hub()", "the 'for your gaps' view shows resources"),
    ("hub.en.html#gaps=P1,C2&stage=idea", "__flow_hub()", "the 'for your gaps' view shows resources"),
    ("tools.html", "document.querySelectorAll('form input, form select').length > 5", "browser tools render their inputs"),
    ("explore.html", "document.querySelectorAll('#list > *, .card, li').length > 50", "directory items render"),
    ("explore.en.html", "document.querySelectorAll('#list > *, .card, li').length > 50", "directory items render"),
    ("pages/ROADMAP.html", "document.querySelectorAll('h2').length > 5", "static page renders"),
    ("pages/guides/01-discover-and-validate-an-opportunity.html", "document.querySelectorAll('h2').length > 2", "static guide renders"),
]

FLOWS = """
window.__flow_diag = function () {
  if (!window.__diag_clicked) {
    var b = document.querySelector('#ssrd-scenarios-list button');
    if (!b) return false;
    b.click(); window.__diag_clicked = true; return false;
  }
  var r = document.getElementById('ssrd-report');
  return !!r && r.textContent.length > 500 && !!r.querySelector('a[href*="hub"]');
};
window.__flow_hub = function () {
  var box = document.getElementById('hub-foryou'), n = document.getElementById('hub-n');
  return !!box && !box.hidden && !!n && parseInt(n.textContent, 10) > 0;
};
"""


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send_head(self):
        if self.path.startswith("/__frame.html"):
            w = self.path.split("w=")[1].split("&")[0] if "w=" in self.path else "390"
            body = ('<!doctype html><html><body style="margin:0"><iframe id="f" style="width:%spx;height:844px;border:0"></iframe>'
                    '<script>document.getElementById("f").src=decodeURIComponent(location.hash.slice(1));</script></body></html>' % w).encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            import io
            return io.BytesIO(body)
        path = self.translate_path(self.path)
        if os.path.isdir(path):
            path = os.path.join(path, "index.html")
        if not path.endswith(".html") or not os.path.isfile(path):
            return super().send_head()
        with open(path, "rb") as f:
            body = f.read()
        i = body.find(b"<head>")
        body = body[:i + 6] + CATCHER + body[i + 6:] if i >= 0 else CATCHER + body
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        import io
        return io.BytesIO(body)


def serve():
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Handler, directory=ROOT))
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def driver_for(name):
    from selenium import webdriver
    if name == "firefox":
        o = webdriver.FirefoxOptions()
        o.add_argument("-headless")
        return webdriver.Firefox(options=o)
    if name == "webkit":
        o = webdriver.WebKitGTKOptions()
        o.binary_location = os.environ.get("WEBKIT_BROWSER", "/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser")
        o.add_argument("--automation")
        return webdriver.WebKitGTK(options=o)
    raise SystemExit("unknown browser: " + name)


def check(drv, base, path, ready, width, timeout=15):
    from urllib.parse import quote
    if width < 1000:
        # Desktop browsers will not shrink a window to phone width, so the page is loaded in an iframe of that width.
        drv.switch_to.default_content()
        drv.get("about:blank")
        drv.get(base + "__frame.html?w=%d#%s" % (width, quote(base + path, safe="")))
        time.sleep(0.5)
        drv.switch_to.frame("f")
        t = time.time() + timeout
        while time.time() < t and drv.execute_script("return document.readyState") != "complete":
            time.sleep(0.2)
    else:
        drv.switch_to.default_content()
        drv.get(base + path)
    drv.execute_script(FLOWS)
    end, ok = time.time() + timeout, False
    while time.time() < end:
        try:
            if drv.execute_script("return !!(%s);" % ready):
                ok = True
                break
        except Exception:
            drv.execute_script(FLOWS)
        time.sleep(0.4)
    errs = drv.execute_script("return window.__errs || [];")
    overflow, inner, catcher = drv.execute_script(
        "return [document.documentElement.scrollWidth - window.innerWidth, window.innerWidth, Array.isArray(window.__errs)];")
    return {"rendered": ok, "errors": errs if catcher else ["error catcher missing"], "overflow_px": max(0, int(overflow)),
            "viewport": int(inner)}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--browsers", default="firefox,webkit")
    ap.add_argument("--json")
    args = ap.parse_args()
    httpd = serve()
    base = "http://127.0.0.1:%d/" % httpd.server_address[1]
    results, failures = [], 0
    for name in args.browsers.split(","):
        drv = driver_for(name)
        caps = drv.capabilities
        version = "%s %s" % (caps.get("browserName"), caps.get("browserVersion"))
        try:
            for w, h in WIDTHS:
                drv.set_window_size(max(w, 1000), h)
                for path, ready, meaning in PAGES:
                    r = check(drv, base, path, ready, w)
                    r.update({"browser": version, "width": w, "page": path, "check": meaning})
                    bad = (not r["rendered"]) or r["errors"] or r["overflow_px"] > 1
                    failures += bool(bad)
                    print("%-4s %-22s %4d/%-4d %-58s %s%s" % ("FAIL" if bad else "ok", version, w, r["viewport"], path,
                          "" if r["rendered"] else "not rendered; ",
                          ("errors: %s; " % r["errors"] if r["errors"] else "") + ("overflow %dpx" % r["overflow_px"] if r["overflow_px"] > 1 else "")))
                    results.append(r)
        finally:
            drv.quit()
    httpd.shutdown()
    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=1)
    print("%d check(s), %d failure(s)" % (len(results), failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
