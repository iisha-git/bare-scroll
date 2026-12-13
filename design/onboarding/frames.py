# Renders the sixteen static screens (1080x2400) from anim.html.
# Each screen is sampled at the middle of its hold, where every element has
# finished moving, so the stills match what the video shows.
import os, sys, json, time, base64, subprocess, urllib.request
import websocket

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "file://" + os.path.join(HERE, "anim.html")
OUT = os.path.join(HERE, "screens")
PORT = 9347

NAMES = ["01-open", "02-screen-time", "03-the-day", "04-the-year", "05-the-life", "06-turn",
         "07-limit", "08-usage", "09-accessibility", "10-notifications", "11-battery",
         "12-what-closes", "13-channels", "14-sites", "15-ready", "16-when-it-closes"]
TIMES = [1.6, 5.1, 9.2, 13.7, 18.0, 21.5, 25.0, 28.6, 32.0, 36.0, 39.3, 43.0, 46.4, 49.8, 53.4, 58.0]


def main():
    os.makedirs(OUT, exist_ok=True)
    chrome = os.environ.get("CHROME", "google-chrome")
    p = subprocess.Popen([chrome, "--headless=new", "--no-sandbox", "--disable-gpu",
                          "--hide-scrollbars", "--force-device-scale-factor=1",
                          "--remote-debugging-port=%d" % PORT, "--window-size=1080,2400", PAGE],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    ws = None
    for _ in range(160):
        try:
            tabs = json.load(urllib.request.urlopen("http://127.0.0.1:%d/json/list" % PORT, timeout=1))
            pg = [t for t in tabs if t["type"] == "page"]
            if pg:
                ws = pg[0]["webSocketDebuggerUrl"]
                break
        except Exception:
            pass
        time.sleep(0.25)
    if not ws:
        print("could not reach the browser")
        p.kill()
        sys.exit(1)
    c = websocket.create_connection(ws, timeout=60)
    mid = [0]

    def send(m, params=None):
        mid[0] += 1
        i = mid[0]
        c.send(json.dumps({"id": i, "method": m, "params": params or {}}))
        while True:
            r = json.loads(c.recv())
            if r.get("id") == i:
                if "error" in r:
                    raise RuntimeError(r["error"])
                return r

    send("Page.enable")
    send("Runtime.enable")
    send("Emulation.setDeviceMetricsOverride",
         {"width": 1080, "height": 2400, "deviceScaleFactor": 1, "mobile": False})
    for _ in range(160):
        r = send("Runtime.evaluate", {"expression": "window.READY===true", "returnByValue": True})
        if r["result"]["result"].get("value"):
            break
        time.sleep(0.25)
    for name, t in zip(NAMES, TIMES):
        send("Runtime.evaluate", {"expression": "renderAt(%r)" % t})
        r = send("Page.captureScreenshot", {"format": "png", "captureBeyondViewport": True,
                                            "clip": {"x": 0, "y": 0, "width": 1080, "height": 2400, "scale": 1}})
        path = os.path.join(OUT, name + ".png")
        with open(path, "wb") as fh:
            fh.write(base64.b64decode(r["result"]["data"]))
        print("wrote", path)
    c.close()
    p.kill()


main()
