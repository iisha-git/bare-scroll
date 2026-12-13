import subprocess, json, time, urllib.request, base64, os, sys, websocket

PORT = 9345
HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "file://" + os.path.join(HERE, "anim.html")
OUTDIR = os.path.join(HERE, "frames")
FPS = 30

def main():
    args = sys.argv[1:]
    mode = args[0]
    if mode == "times":
        times = [float(x) for x in args[1:]]
    else:
        f0, f1 = int(args[1]), int(args[2])
        times = [f / FPS for f in range(f0, f1)]
    os.makedirs(OUTDIR, exist_ok=True)
    p = subprocess.Popen(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
                          "--hide-scrollbars", "--force-device-scale-factor=1",
                          "--remote-debugging-port=%d" % PORT, "--window-size=1080,2400", PAGE],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    ws = None
    for _ in range(120):
        try:
            tabs = json.load(urllib.request.urlopen("http://127.0.0.1:%d/json/list" % PORT, timeout=1))
            pg = [t for t in tabs if t["type"] == "page" and "anim.html" in t.get("url", "")]
            if not pg:
                pg = [t for t in tabs if t["type"] == "page"]
            if pg:
                ws = pg[0]["webSocketDebuggerUrl"]; break
        except Exception:
            pass
        time.sleep(0.25)
    if not ws:
        print("no ws"); p.kill(); sys.exit(1)
    c = websocket.create_connection(ws, timeout=60)
    mid = [0]
    def send(method, params=None):
        mid[0] += 1; i = mid[0]
        c.send(json.dumps({"id": i, "method": method, "params": params or {}}))
        while True:
            m = json.loads(c.recv())
            if m.get("id") == i:
                if "error" in m:
                    raise RuntimeError(m["error"])
                return m
    send("Page.enable"); send("Runtime.enable")
    send("Emulation.setDeviceMetricsOverride", {"width": 1080, "height": 2400, "deviceScaleFactor": 1, "mobile": False})
    ok = False
    for _ in range(120):
        r = send("Runtime.evaluate", {"expression": "window.READY===true", "returnByValue": True})
        if r["result"]["result"].get("value"):
            ok = True; break
        time.sleep(0.25)
    if not ok:
        print("fonts/renderer not ready"); p.kill(); sys.exit(1)
    t0 = time.time()
    for t in times:
        send("Runtime.evaluate", {"expression": "renderAt(%r)" % t})
        r = send("Page.captureScreenshot", {"format": "png", "captureBeyondViewport": True, "clip": {"x":0,"y":0,"width":1080,"height":2400,"scale":1}})
        name = ("f%05d.png" % int(round(t * FPS))) if mode != "times" else ("t%06.2f.png" % t)
        with open(os.path.join(OUTDIR, name), "wb") as fh:
            fh.write(base64.b64decode(r["result"]["data"]))
    print("captured %d frames in %.1fs" % (len(times), time.time() - t0))
    c.close(); p.kill()

main()
