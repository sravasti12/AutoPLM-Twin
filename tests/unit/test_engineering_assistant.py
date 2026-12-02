from pathlib import Path
from unittest.mock import patch

import pytest
from streamlit.testing.v1 import AppTest

from app.demo_scenarios import load_vehicle_baseline
from dashboard.engineering_assistant import finding_links
from dashboard.vehicle_scene import build_vehicle_scene


def test_assistant_links_use_explicit_findings_and_actual_scene_records_only():
    identifier = "synthetic-hardware-revision-drift"
    scene = build_vehicle_scene(load_vehicle_baseline(identifier), "F0000-standard", synthetic=True)
    links = finding_links(identifier, scene.nodes)
    assert any("F0000-brake" in ids for ids in links.values())
    assert not any("F0000-touring" in ids or "F0000-ECR" in ids for ids in links.values())
    node = next(n for n in scene.nodes if n.id == "F0000-brake")
    node.record = None
    assert not any(node.id in ids for ids in finding_links(identifier, scene.nodes).values())
    assert not finding_links("synthetic-equivalent", scene.nodes)
    with pytest.raises(KeyError):
        finding_links("private-job-id", scene.nodes)


def test_precomputed_panel_selects_record_without_http_llm_or_approval_controls():
    with patch("httpx.request", side_effect=AssertionError("Public assistant used HTTP")):
        view = AppTest.from_file(Path("dashboard/streamlit_app.py").resolve(), default_timeout=30).run()
        view.selectbox[0].select("synthetic-hardware-revision-drift").run()
        assert not view.exception
        assert any("not a live LLM" in caption.value for caption in view.caption)
        selector = next(item for item in view.selectbox if item.label == "Inspect finding-linked record")
        selector.select("F0000-brake-sw").run()
        assert not view.exception
        assert next(item for item in view.selectbox if item.label == "3D component").value == "F0000-brake-sw"
        assert not view.main.button and not view.main.text_input
