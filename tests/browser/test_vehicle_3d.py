"""Opt-in real Edge/WebGL acceptance. Uses only loopback synthetic fixture and local assets."""

import base64
import copy
import json
import os
import socket
import subprocess
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from importlib.resources import files
from pathlib import Path
from urllib.parse import urlsplit

import httpx
import pytest
from websockets.sync.client import connect

from app.demo_scenarios import load_vehicle_baseline, load_vehicle_pair
from app.playback import load_playback
from app.scenario_explorer import SCENARIOS, run_scenario
from dashboard.scenario_workspace import apply_recorded_runtime
from dashboard.vehicle_comparison import build_vehicle_comparison
from dashboard.vehicle_scene import build_vehicle_scene

pytestmark = [pytest.mark.browser, pytest.mark.skipif(
    os.getenv("AUTOPLM_BROWSER_TESTS") != "1", reason="Real browser acceptance is explicitly opt-in"
)]


class Browser:
    def __init__(self, socket_url):
        self.connection = connect(socket_url, open_timeout=10, close_timeout=2, max_size=30_000_000)
        self.ws = self.connection.__enter__()
        self.counter = 0
        self.contexts = {}
        self.errors = []
        self.requests = []
        self.command("Runtime.enable")
        self.command("Page.enable")
        self.command("Network.enable")

    def command(self, method, params=None):
        self.counter += 1
        identifier = self.counter
        self.ws.send(json.dumps({"id": identifier, "method": method, "params": params or {}}))
        while True:
            message = json.loads(self.ws.recv(timeout=35))
            if message.get("method") == "Runtime.executionContextCreated":
                context = message["params"]["context"]
                if context.get("auxData", {}).get("isDefault"):
                    self.contexts[context["auxData"]["frameId"]] = context["id"]
            if message.get("method") == "Runtime.exceptionThrown":
                self.errors.append(message["params"]["exceptionDetails"].get("text"))
            if message.get("method") == "Network.requestWillBeSent":
                self.requests.append(message["params"]["request"]["url"])
            if message.get("id") == identifier:
                assert "error" not in message, message.get("error")
                return message.get("result", {})

    def evaluate(self, expression, component=False):
        params = {"expression": expression, "returnByValue": True}
        if component:
            frame = self.command("Page.getFrameTree")["frameTree"]["childFrames"][0]["frame"]["id"]
            params["contextId"] = self.contexts[frame]
        result = self.command("Runtime.evaluate", params)
        assert "exceptionDetails" not in result, result.get("exceptionDetails")
        return result.get("result", {}).get("value")

    def wait(self, expression, component=True):
        deadline = time.monotonic() + 25
        while time.monotonic() < deadline:
            try:
                value = self.evaluate(expression, component)
                if value:
                    return value
            except (KeyError, IndexError):
                pass
            time.sleep(.1)
        raise AssertionError("Browser did not satisfy acceptance condition")

    def snapshot(self):
        return self.evaluate("window.vehicle3dDiagnostics()", True)

    def control(self, identifier, value, checkbox=False):
        prop = "checked" if checkbox else "value"
        self.evaluate(f"(()=>{{let e=document.getElementById({json.dumps(identifier)});"
                      f"e.{prop}={json.dumps(value)};e.dispatchEvent(new Event('input'));"
                      "e.dispatchEvent(new Event('change'));})()", True)


@pytest.fixture(scope="module")
def browser(tmp_path_factory):
    edge = Path(os.getenv(
        "AUTOPLM_EDGE_EXECUTABLE", r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    ))
    assert edge.is_file(), "Set AUTOPLM_EDGE_EXECUTABLE to an installed Chromium/Edge executable"
    assets = Path(str(files("dashboard").joinpath("vehicle_component"))).resolve()
    scenes = {
        name: build_vehicle_scene(load_vehicle_baseline(name), "F0000-standard", synthetic=True)
        .model_dump(mode="json")
        for name in ("synthetic-equivalent", "synthetic-hardware-revision-drift")
    }
    scene = scenes["synthetic-equivalent"]
    comparison = build_vehicle_comparison(*load_vehicle_pair("synthetic-hardware-revision-drift"),
                                         "F0000-standard", synthetic=True).model_dump(mode="json")
    original = load_vehicle_baseline()
    removed_records = copy.deepcopy(original)
    variant = next(row for row in removed_records if row["id"] == "F0000-standard")
    variant["installed_ecus"].remove("F0000-brake")
    variant["software_configuration"].pop("F0000-brake")
    removed = build_vehicle_comparison(original, removed_records, variant["id"],
                                       synthetic=True).model_dump(mode="json")
    scenarios = {}
    for definition in SCENARIOS:
        result = run_scenario(definition.scenario_id)
        views = build_vehicle_comparison(result.baseline.documents(), result.candidate.documents(),
                                          "F0000-standard", synthetic=True)
        apply_recorded_runtime(views, result)
        scenarios[definition.scenario_id] = views.model_dump(mode="json")
    playbacks = {}
    for identifier in ("normal", "sensor-failure"):
        records, recording = load_playback(identifier)
        playbacks[identifier] = {"scene": build_vehicle_scene(records, recording.variant_id, synthetic=True)
                                .model_dump(mode="json"), "playback": recording.model_dump(mode="json")}
    harness = """<!doctype html><html><head>
      <meta name="viewport" content="width=device-width,initial-scale=1">
      </head><body style="margin:0"><iframe id="frame" title="Vehicle test"
      style="border:0;width:100%;height:950px" src="/component/index.html"></iframe><script>
      window.payload=SCENE;window.selections=[];
      window.sendScene=()=>document.getElementById('frame').contentWindow.postMessage({type:'streamlit:render',
        args:{scene:window.payload,selected_id:window.selected||'F0000-brake',...(window.extra||{})}},location.origin);
      window.addEventListener('message',e=>{if(e.data.type==='streamlit:componentReady')window.sendScene();
        if(e.data.type==='streamlit:setFrameHeight')document.getElementById('frame').style.height=e.data.height+'px';
        if(e.data.type==='streamlit:setComponentValue'){window.selected=e.data.value.id;window.selections.push(e.data.value);window.sendScene();}});
      </script></body></html>""".replace("SCENE", json.dumps(scene))

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            path = urlsplit(self.path).path
            if path == "/":
                content, mime = harness.encode(), "text/html"
            elif path == "/drift":
                content = json.dumps(scenes["synthetic-hardware-revision-drift"]).encode()
                mime = "application/json"
            elif path == "/comparison":
                content, mime = json.dumps(comparison).encode(), "application/json"
            elif path == "/removed":
                content, mime = json.dumps(removed).encode(), "application/json"
            elif path.startswith("/scenario/") and path.removeprefix("/scenario/") in scenarios:
                content = json.dumps(scenarios[path.removeprefix("/scenario/")]).encode()
                mime = "application/json"
            elif path.startswith("/playback/") and path.removeprefix("/playback/") in playbacks:
                content = json.dumps(playbacks[path.removeprefix("/playback/")]).encode()
                mime = "application/json"
            elif path.startswith("/component/"):
                candidate = (assets / path.removeprefix("/component/")).resolve()
                if not candidate.is_relative_to(assets) or not candidate.is_file():
                    self.send_error(404)
                    return
                content = candidate.read_bytes()
                mime = {".js": "text/javascript", ".html": "text/html", ".css": "text/css"}.get(
                    candidate.suffix, "application/octet-stream")
            else:
                self.send_response(204)
                self.end_headers()
                return
            self.send_response(200)
            self.send_header("Content-Type", mime)
            self.end_headers()
            self.wfile.write(content)

        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    profile = tmp_path_factory.mktemp("isolated-edge")
    process = subprocess.Popen([
        str(edge), "--headless=new", "--no-first-run", "--disable-extensions",
        f"--remote-debugging-port={port}", f"--user-data-dir={profile}", "about:blank",
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
       creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    session = None
    try:
        deadline = time.monotonic() + 25
        while time.monotonic() < deadline:
            try:
                targets = httpx.get(f"http://127.0.0.1:{port}/json/list", trust_env=False, timeout=2).json()
                target = next(target for target in targets if target["type"] == "page")
                session = Browser(target["webSocketDebuggerUrl"])
                break
            except (httpx.HTTPError, StopIteration):
                time.sleep(.2)
        assert session, "Isolated Edge DevTools did not start"
        session.command("Emulation.setDeviceMetricsOverride", {
            "width": 1280, "height": 1000, "deviceScaleFactor": 1, "mobile": False,
        })
        session.command("Page.navigate", {"url": f"http://127.0.0.1:{server.server_port}/"})
        session.wait("typeof window.vehicle3dDiagnostics === 'function'")
        assert session.snapshot()["webgl"], "WebGL unavailable; fallback does not satisfy 3D acceptance"
        yield session
    finally:
        server.shutdown()
        if session:
            try:
                session.command("Browser.close")
            except Exception:
                pass
            session.connection.__exit__(None, None, None)
        if process.poll() is None:
            process.terminate()


def test_webgl_rendering_camera_controls_selection_and_record_status(browser):
    initial = browser.snapshot()
    assert initial["triangles"] > 100 and len(initial["nodes"]) == 11
    browser.control("camera", "front")
    assert browser.snapshot()["camera"] != initial["camera"]
    browser.evaluate("document.getElementById('reset').click()", True)
    assert browser.snapshot()["camera"] == initial["camera"]
    browser.control("search", "gateway")
    assert browser.evaluate("document.querySelectorAll('.component').length", True) == 2
    browser.evaluate("document.querySelector('[data-id=\"F0000-gateway\"]').click()", True)
    assert browser.snapshot()["selectedId"] == "F0000-gateway"
    assert browser.evaluate("window.selections.length") == 1
    browser.evaluate("window.selected='F0000-brake';window.sendScene()")
    browser.wait("window.vehicle3dDiagnostics().selectedId === 'F0000-brake'")
    assert browser.snapshot()["camera"] == initial["camera"]
    # A sidebar selection must not suppress a subsequent repeat canvas selection.
    browser.evaluate("document.querySelector('[data-id=\"F0000-gateway\"]').click()", True)
    assert browser.evaluate("window.selections.length") == 2
    for preset in ("rear", "side", "top", "iso"):
        browser.control("camera", preset)
        assert browser.snapshot()["webgl"]


def test_body_explosion_layers_expansion_mobile_and_console(browser):
    browser.control("body", False, True)
    assert browser.snapshot()["bodyVisible"] is False
    browser.control("opacity", ".65")
    assert browser.snapshot()["opacity"] == .65
    browser.control("explode", "1.2")
    assert browser.snapshot()["explosion"] == 1.2
    browser.control("layer", "dependencies")
    assert browser.snapshot()["connectionsVisible"]
    browser.control("layer", "mechanical")
    assert not any(node["visible"] for node in browser.snapshot()["nodes"])
    browser.control("layer", "overview")
    browser.control("body", True, True)
    browser.control("explode", "0")
    browser.evaluate("document.getElementById('expand').click()", True)
    assert browser.evaluate("document.getElementById('viewport').clientHeight", True) == 730
    browser.evaluate("document.getElementById('expand').click()", True)
    browser.command("Emulation.setDeviceMetricsOverride", {
        "width": 390, "height": 844, "deviceScaleFactor": 1, "mobile": True,
    })
    browser.wait("document.getElementById('viewport').clientWidth < 400")
    assert browser.evaluate("document.documentElement.scrollWidth <= 390", True)
    browser.command("Emulation.setTouchEmulationEnabled", {"enabled": True, "maxTouchPoints": 2})
    bounds = browser.evaluate("document.querySelector('canvas').getBoundingClientRect().toJSON()", True)
    before_touch = browser.snapshot()["camera"]
    x, y = bounds["x"] + bounds["width"] / 2, bounds["y"] + bounds["height"] / 2
    for event, points in (("touchStart", [{"x": x, "y": y, "id": 1}]),
                          ("touchMove", [{"x": x + 35, "y": y + 20, "id": 1}]),
                          ("touchEnd", [])):
        browser.command("Input.dispatchTouchEvent", {"type": event, "touchPoints": points})
    assert browser.snapshot()["camera"] != before_touch
    destination = Path("artifacts/phase1-browser")
    destination.mkdir(parents=True, exist_ok=True)
    screenshot = browser.command("Page.captureScreenshot", {"format": "png"})["data"]
    (destination / "vehicle-3d-mobile.png").write_bytes(base64.b64decode(screenshot))
    browser.command("Emulation.setTouchEmulationEnabled", {"enabled": False})
    assert not browser.errors
    assert all(urlsplit(url).hostname in ("127.0.0.1", None) for url in browser.requests)


def load_recording(browser, identifier):
    browser.evaluate(f"fetch('/playback/{identifier}').then(r=>r.json()).then(p=>{{window.payload=p.scene;"
                     "window.extra={comparison_mode:'Behavioral playback',playback:p.playback};"
                     "window.sendScene()})")
    browser.wait(f"window.vehicle3dDiagnostics().playback.traceId==={json.dumps(identifier)}")


def capture_playback(browser, name):
    destination = Path("artifacts/phase4-browser")
    destination.mkdir(parents=True, exist_ok=True)
    bounds = browser.command("Page.getLayoutMetrics")["cssContentSize"]
    screenshot = browser.command("Page.captureScreenshot", {"format": "png", "captureBeyondViewport": True,
        "clip": {"x": 0, "y": 0, "width": bounds["width"], "height": bounds["height"], "scale": 1}})["data"]
    (destination / name).write_bytes(base64.b64decode(screenshot))


def test_playback_clock_controls_evidence_routes_and_selection_persist(browser):
    browser.command("Emulation.setDeviceMetricsOverride", {
        "width": 1280, "height": 1100, "deviceScaleFactor": 1, "mobile": False,
    })
    load_recording(browser, "normal")
    state = browser.snapshot()
    assert state["playback"]["time"] == 0 and state["playback"]["eventCount"] == 4
    assert not state["playback"]["playing"]
    browser.control("playback-timeline", "1.1")
    state = browser.snapshot()
    assert state["playback"]["eventCount"] == 12 and len(state["signalHighlights"]) == 3
    assert all(event["state"] == "ACTIVE" for event in state["playback"]["states"].values())
    browser.evaluate("document.getElementById('playback-history-wrap').open=true", True)
    assert browser.evaluate("document.querySelectorAll('#playback-history tr').length", True) == 12
    browser.evaluate("document.querySelector('#playback-history tr:last-child button').click()", True)
    browser.wait("window.vehicle3dDiagnostics().selectedId==='F0000-cluster'")
    assert browser.snapshot()["playback"]["time"] == 1.1
    capture_playback(browser, "normal.png")
    camera = browser.snapshot()["camera"]
    browser.evaluate("document.getElementById('playback-restart').click()", True)
    assert browser.snapshot()["playback"]["time"] == 0 and browser.snapshot()["camera"] == camera
    assert browser.evaluate("document.getElementById('playback-status').textContent", True) == "Paused"
    browser.control("playback-speed", "4")
    browser.evaluate("document.getElementById('playback-play').click()", True)
    browser.wait("window.vehicle3dDiagnostics().playback.time>0.2")
    browser.evaluate("document.getElementById('playback-pause').click()", True)
    paused = browser.snapshot()["playback"]["time"]
    time.sleep(.15)
    assert browser.snapshot()["playback"]["time"] == paused
    assert browser.snapshot()["playback"]["speed"] == 4
    browser.control("playback-timeline", "5.1")
    assert browser.snapshot()["playback"]["eventCount"] == 28
    browser.control("playback-timeline", "4.9")
    browser.evaluate("document.getElementById('playback-play').click()", True)
    browser.wait("!window.vehicle3dDiagnostics().playback.playing && "
                 "window.vehicle3dDiagnostics().playback.time===5.1")
    assert browser.evaluate("document.getElementById('playback-status').textContent", True) == (
        "Playback ended")
    browser.evaluate("document.getElementById('playback-play').click()", True)
    browser.wait("window.vehicle3dDiagnostics().playback.playing")
    assert browser.snapshot()["playback"]["time"] < 5.1
    browser.evaluate("document.getElementById('playback-pause').click()", True)


def test_playback_faults_are_recorded_and_hide_on_exit_and_mobile_fits(browser):
    load_recording(browser, "sensor-failure")
    assert browser.snapshot()["playback"]["time"] == 0
    browser.control("playback-timeline", "2.1")
    assert len(browser.snapshot()["signalHighlights"]) == 3
    browser.control("playback-timeline", "3.1")
    state = browser.snapshot()
    assert state["playback"]["eventCount"] == 20 and not state["signalHighlights"]
    sensor = next(n for n in state["nodes"] if n["id"] == "F0000-speed_sensor")
    assert sensor["runtimeState"] == "FAILED" and sensor["fill"] == "#e85b70"
    assert sensor["status"] == "verified" and sensor["differences"] == 0
    assert state["playback"]["states"]["F0000-gateway"]["state"] == "DEGRADED"
    browser.control("search", "speed_sensor")
    browser.evaluate("document.querySelector('[data-id=\"F0000-speed_sensor\"]').click()", True)
    browser.wait("window.vehicle3dDiagnostics().selectedId==='F0000-speed_sensor'")
    capture_playback(browser, "sensor-failure.png")
    browser.control("playback-routes", False, True)
    browser.control("playback-timeline", "1.1")
    assert not browser.snapshot()["signalHighlights"]
    browser.control("playback-routes", True, True)
    assert len(browser.snapshot()["signalHighlights"]) == 3
    browser.command("Emulation.setDeviceMetricsOverride", {
        "width": 390, "height": 844, "deviceScaleFactor": 1, "mobile": True,
    })
    browser.wait("document.documentElement.scrollWidth<=390")
    capture_playback(browser, "mobile.png")
    browser.evaluate("document.getElementById('playback-play').click()", True)
    browser.evaluate("window.extra={comparison_mode:'Difference overlay'};window.sendScene()")
    browser.wait("!window.vehicle3dDiagnostics().playback.available")
    assert not browser.snapshot()["playback"]["playing"] and not browser.snapshot()["signalHighlights"]
    assert not browser.errors
    assert all(urlsplit(url).hostname in ("127.0.0.1", None) for url in browser.requests)


def test_removed_members_are_selectable_ghosts_only_in_overlay(browser):
    browser.command("Emulation.setDeviceMetricsOverride", {
        "width": 1280, "height": 1000, "deviceScaleFactor": 1, "mobile": False,
    })
    browser.evaluate("fetch('/removed').then(r=>r.json()).then(p=>{window.removed=p;window.payload=p.overlay;"
                     "window.extra={comparison_mode:'Difference overlay'};window.sendScene()})")
    browser.wait("window.vehicle3dDiagnostics().nodes.some(n=>n.id==='F0000-brake' && "
                 "n.changeState==='removed' && !n.present && n.visible && n.outlineVisible)")
    browser.evaluate("document.querySelector('#explorer [data-id=\"F0000-gateway\"]').click();"
                     "document.querySelector('#explorer [data-id=\"F0000-brake\"]').click()", True)
    assert browser.snapshot()["selectedId"] == "F0000-brake"
    assert browser.evaluate("window.selections.at(-1).id") == "F0000-brake"
    browser.evaluate("window.payload=window.removed.target;window.extra={comparison_mode:'Migrated target'};"
                     "window.sendScene()")
    browser.wait("window.vehicle3dDiagnostics().nodes.some(n=>n.id==='F0000-brake' && !n.visible)")
    browser.evaluate("window.payload=window.removed.source;window.extra={comparison_mode:'Source'};"
                     "window.sendScene()")
    browser.wait("window.vehicle3dDiagnostics().nodes.some(n=>n.id==='F0000-brake' && "
                 "n.present && n.visible && !n.outlineVisible)")
    assert all(urlsplit(url).hostname in ("127.0.0.1", None) for url in browser.requests)


def test_native_orbit_pan_zoom_and_mesh_hover_selection(browser):
    browser.command("Emulation.setDeviceMetricsOverride", {
        "width": 1280, "height": 1000, "deviceScaleFactor": 1, "mobile": False,
    })
    browser.evaluate("document.getElementById('reset').click()", True)
    before = browser.snapshot()
    for button, buttons in (("left", 1), ("right", 2)):
        browser.command("Input.dispatchMouseEvent", {
            "type": "mousePressed", "x": 720, "y": 340, "button": button, "clickCount": 1,
        })
        browser.command("Input.dispatchMouseEvent", {
            "type": "mouseMoved", "x": 780, "y": 370, "button": button, "buttons": buttons,
        })
        browser.command("Input.dispatchMouseEvent", {
            "type": "mouseReleased", "x": 780, "y": 370, "button": button, "clickCount": 1,
        })
    assert browser.snapshot()["camera"] != before["camera"]
    assert browser.snapshot()["target"] != before["target"]
    previous = browser.snapshot()["camera"]
    browser.command("Input.dispatchMouseEvent", {
        "type": "mouseWheel", "x": 720, "y": 340, "deltaY": -180, "deltaX": 0,
    })
    browser.wait(f"JSON.stringify(window.vehicle3dDiagnostics().camera)!=={json.dumps(json.dumps(previous))}")
    browser.evaluate("document.getElementById('reset').click()", True)
    node = next(node for node in browser.snapshot()["nodes"] if node["id"] == "F0000-speed_sensor-sw")
    x, y = node["screen"]
    browser.command("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": x, "y": y})
    browser.wait("!document.getElementById('tooltip').hidden")
    assert "F0000-speed_sensor-sw" in browser.evaluate("document.getElementById('tooltip').textContent", True)
    for event in ("mousePressed", "mouseReleased"):
        browser.command("Input.dispatchMouseEvent", {
            "type": event, "x": x, "y": y, "button": "left", "clickCount": 1,
        })
    assert browser.snapshot()["selectedId"] == "F0000-speed_sensor-sw"


def test_existing_synthetic_drift_uses_python_failure_status_and_capture(browser):
    browser.evaluate("fetch('/drift').then(r=>r.json()).then(p=>{window.payload=p;window.sendScene()})")
    browser.wait("window.vehicle3dDiagnostics().nodes.some(n=>n.id==='F0000-brake' && n.status==='failed')")
    destination = Path("artifacts/phase1-browser")
    destination.mkdir(parents=True, exist_ok=True)
    browser.command("Emulation.setDeviceMetricsOverride", {
        "width": 1280, "height": 1000, "deviceScaleFactor": 1, "mobile": False,
    })
    screenshot = browser.command("Page.captureScreenshot", {"format": "png"})["data"]
    (destination / "vehicle-3d-desktop.png").write_bytes(base64.b64decode(screenshot))
    (destination / "render-evidence.json").write_text(json.dumps(browser.snapshot(), indent=2))


def test_webgl_and_missing_asset_fallback_preserve_svg_keyboard_selection(browser):
    hook = browser.command("Page.addScriptToEvaluateOnNewDocument", {"source": """
      const original = HTMLCanvasElement.prototype.getContext;
      HTMLCanvasElement.prototype.getContext = function(kind,...args) {
        return /webgl/i.test(kind) ? null : original.call(this,kind,...args);
      };
    """})["identifier"]
    browser.command("Page.reload")
    browser.wait("typeof window.vehicle3dDiagnostics==='function' && window.vehicle3dDiagnostics().fallback")
    for key in ("Enter", " "):
        browser.evaluate("document.querySelector('[data-record=\"F0000-brake\"]')"
                         ".dispatchEvent(new KeyboardEvent('keydown',"
                         f"{{key:{json.dumps(key)},bubbles:true}}))",
                         True)
    assert browser.evaluate("window.selections.length") == 2
    assert browser.evaluate("window.selections.every(s=>s.id==='F0000-brake')")
    browser.command("Page.removeScriptToEvaluateOnNewDocument", {"identifier": hook})
    browser.command("Network.setBlockedURLs", {"urls": ["*vehicle3d.js"]})
    browser.command("Page.reload")
    browser.wait("typeof window.vehicle3dDiagnostics==='function' && window.vehicle3dDiagnostics().fallback")
    assert browser.evaluate("document.querySelectorAll('#vehicle [data-record]').length", True) > 0
    # The exact same bridge must still serve the existing private SVG workspace.
    browser.evaluate("window.svg=window.payload.fallback_svg;document.getElementById('frame').contentWindow"
                     ".postMessage({type:'streamlit:render',args:{svg:window.svg}},location.origin)")
    browser.wait("document.getElementById('fallback-message').textContent==='Interactive 2D vehicle'")
    browser.command("Network.setBlockedURLs", {"urls": []})


def test_comparison_views_camera_link_selection_and_responsive_stack(browser):
    browser.command("Page.reload")
    browser.wait("typeof window.vehicle3dDiagnostics==='function' && window.vehicle3dDiagnostics().webgl")
    browser.command("Emulation.setDeviceMetricsOverride", {
        "width": 1500, "height": 1100, "deviceScaleFactor": 1, "mobile": False,
    })
    browser.evaluate("fetch('/comparison').then(r=>r.json()).then(p=>{window.pair=p;window.payload=p.target;"
                     "window.extra={source_scene:p.source,comparison_mode:'Side-by-side'};window.sendScene()})")
    browser.wait("window.vehicleComparisonDiagnostics?.().sideBySide")
    browser.control("camera", "front")
    state = browser.evaluate("window.vehicleComparisonDiagnostics()", True)
    assert state["linked"] and state["source"]["camera"] == state["target"]["camera"]
    assert state["source"]["target"] == state["target"]["target"]
    assert state["source"]["triangles"] > 100 and state["target"]["triangles"] > 100
    browser.control("sync-cameras", False, True)
    browser.control("target-camera", "top")
    state = browser.evaluate("window.vehicleComparisonDiagnostics()", True)
    assert state["source"]["camera"] != state["target"]["camera"]
    browser.control("sync-cameras", True, True)
    state = browser.evaluate("window.vehicleComparisonDiagnostics()", True)
    assert state["source"]["camera"] == state["target"]["camera"]
    assert browser.evaluate("document.querySelectorAll('[id]').length==="
                            "new Set([...document.querySelectorAll('[id]')].map(n=>n.id)).size", True)
    browser.evaluate("document.querySelector('#target-explorer [data-id=\"F0000-brake\"]').click()", True)
    browser.wait("window.vehicleComparisonDiagnostics().source.selectedId==='F0000-brake' && "
                 "window.vehicleComparisonDiagnostics().target.selectedId==='F0000-brake'")
    state = browser.evaluate("window.vehicleComparisonDiagnostics()", True)
    left = next(n for n in state["source"]["nodes"] if n["id"] == "F0000-brake")
    right = next(n for n in state["target"]["nodes"] if n["id"] == "F0000-brake")
    assert left["status"] == "verified" and right["status"] == "failed"
    assert left["changeState"] == right["changeState"] == "modified" and right["differences"]
    # A second renderer can render triangles while its CSS is broken; check actual layout, too.
    assert browser.evaluate("document.getElementById('target-viewport').clientHeight", True) == 500
    assert browser.evaluate("document.getElementById('target-components').clientHeight", True) <= 185
    assert browser.evaluate("getComputedStyle(document.getElementById('target-explorer')).backgroundColor",
                            True) == "rgb(16, 28, 44)"
    assert browser.evaluate("document.getElementById('target-camera').value === "
                            "document.getElementById('camera').value", True)
    destination = Path("artifacts/phase2-browser")
    destination.mkdir(parents=True, exist_ok=True)
    browser.control("camera", "iso")
    screenshot = browser.command("Page.captureScreenshot", {"format": "png"})["data"]
    (destination / "source-target-desktop.png").write_bytes(base64.b64decode(screenshot))
    (destination / "comparison-evidence.json").write_text(
        json.dumps(browser.evaluate("window.vehicleComparisonDiagnostics()", True), indent=2), "utf-8")
    for mode, field in (("Source", "source"), ("Migrated target", "target"),
                        ("Difference overlay", "overlay")):
        browser.evaluate(f"window.extra={{comparison_mode:{json.dumps(mode)}}};"
                         f"window.payload=window.pair.{field};window.sendScene()")
        browser.wait("!window.vehicleComparisonDiagnostics().sideBySide")
        assert browser.snapshot()["overlayEnabled"] is (mode == "Difference overlay")
        if mode != "Difference overlay":
            assert not any(node["outlineVisible"] for node in browser.snapshot()["nodes"])
        assert browser.evaluate("document.querySelectorAll('#comparison-grid canvas').length", True) == 2
    browser.evaluate("window.payload=window.pair.target;window.extra={source_scene:window.pair.source,"
                     "comparison_mode:'Side-by-side'};window.sendScene()")
    browser.wait("window.vehicleComparisonDiagnostics().sideBySide")
    browser.command("Emulation.setDeviceMetricsOverride", {
        "width": 390, "height": 844, "deviceScaleFactor": 1, "mobile": True,
    })
    browser.wait("document.documentElement.scrollWidth<=390")
    assert browser.evaluate("getComputedStyle(document.getElementById('comparison-grid'))."
                            "gridTemplateColumns.split(' ').length", True) == 1
    assert browser.evaluate("document.getElementById('target-explorer').getBoundingClientRect().top >= "
                            "document.getElementById('explorer').getBoundingClientRect().bottom", True)
    screenshot = browser.command("Page.captureScreenshot", {"format": "png"})["data"]
    (destination / "source-target-mobile.png").write_bytes(base64.b64decode(screenshot))
    assert not browser.errors


@pytest.mark.parametrize("identifier", [item.scenario_id for item in SCENARIOS])
def test_synthetic_scenario_results_drive_actual_webgl_overlays(browser, identifier):
    browser.command("Emulation.setDeviceMetricsOverride", {
        "width": 1280, "height": 1100, "deviceScaleFactor": 1, "mobile": False,
    })
    browser.evaluate(f"fetch('/scenario/{identifier}').then(r=>r.json()).then(p=>{{window.scenario=p;"
                     f"window.scenarioId={json.dumps(identifier)};"
                     "window.payload=p.overlay;window.extra={comparison_mode:'Difference overlay'};"
                     "window.selected='F0000-brake';window.sendScene()})")
    browser.wait(f"window.parent.scenarioId==={json.dumps(identifier)} && "
                 "!window.vehicleComparisonDiagnostics().sideBySide && "
                 "window.vehicle3dDiagnostics().viewId===window.parent.scenario.overlay.view_id")
    state = browser.snapshot()
    assert state["webgl"] and state["triangles"] > 100
    if identifier == "mechanical-change":
        marker = next(n for n in state["nodes"] if n["id"] == "M-MOUNT")
        assert marker["changeState"] == "modified" and marker["outlineVisible"]
        browser.control("layer", "mechanical")
        assert {n["id"] for n in browser.snapshot()["nodes"] if n["visible"]} == {
            "M-MOUNT", "M-FRONT", "M-CHASSIS"}
        browser.evaluate("document.querySelector('[data-id=\"M-MOUNT\"]').click()", True)
        assert browser.snapshot()["selectedId"] == "M-MOUNT"
        browser.control("layer", "overview")
    if identifier == "runtime-sensor":
        assert next(n for n in state["nodes"] if n["id"] == "F0000-speed_sensor")["status"] == "failed"
        assert next(n for n in state["nodes"] if n["id"] == "F0000-gateway")["status"] == "review"
    if identifier in ("mechanical-change", "runtime-sensor"):
        destination = Path("artifacts/phase3-browser")
        destination.mkdir(parents=True, exist_ok=True)
        screenshot = browser.command("Page.captureScreenshot", {"format": "png"})["data"]
        (destination / f"{identifier}.png").write_bytes(base64.b64decode(screenshot))
    assert not browser.errors
