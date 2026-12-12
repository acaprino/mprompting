"""Exercise the plugin carried in the project using an isolated consumer, without API calls."""
import json
import os
from pathlib import Path
import subprocess
import sys

import pytest

if not os.environ.get("MURO_PROJECT"):
    pytest.skip("Set MURO_PROJECT to the unpacked store project", allow_module_level=True)

PROJECT = Path(os.environ["MURO_PROJECT"]).resolve()
SLUG = "mprompting"
PLUGIN = PROJECT / "release" / SLUG / "adapters" / "codex" / "skills" / SLUG
CASES = json.loads((PROJECT / "eval-cases.json").read_text(encoding="utf-8"))["cases"]


@pytest.fixture
def run(tmp_path, monkeypatch):
    monkeypatch.setenv("MURO_STATE_HOME", str(tmp_path / "state"))
    project = tmp_path / "consumer project"
    project.mkdir()

    def invoke(action, *args):
        reply = subprocess.run(
            [sys.executable, "-I", str(PLUGIN / "muro.py"), action, "--project", str(project), *args],
            cwd=project, text=True, encoding="utf-8", capture_output=True, timeout=30,
        )
        assert reply.returncode == 0, reply.stderr
        return json.loads(reply.stdout)

    return invoke


def test_every_intent_has_an_explicit_routing_expectation(run):
    catalog = run("plan", "--compact", "--task", "Inspect this catalog")["catalog"]
    observed = {(row["id"], intent["id"]) for row in catalog for intent in row["intents"]}
    expected = {(s["capability"], s["intent"]) for c in CASES for s in c["expect"].get("selections", [])}
    assert observed == expected and observed
    assert any(c["expect"]["status"] == "no_match" for c in CASES)


@pytest.mark.parametrize("status", ["pass", "not-tested"])
def test_checked_map_supersedes_the_direct_result(run, status):
    producer, consumer, key = "agent-context", "prompt-contract", "agent_context"
    case = next(c for c in CASES if c["id"] == "review-agent-tool-definitions-contract-new")
    run("record", "--direct", "--capability", producer, "--outputs-json", json.dumps({key: "original"}))
    assert run("inputs", "--capability", consumer)["recorded_outputs"][key] == "original"
    options = ["--task", case["task"], "--compact", "--focus", producer + "," + consumer]
    request = run("plan", *options)
    selections = [{**s, "reason": "Recorded fixture"} for s in case["expect"]["selections"]]
    decision = {**request["context"], "status": "selected", "selections": selections,
                "reason": "Exercise a recorded route.", "questions": []}
    step = run("plan", *options, "--classification-json", json.dumps(decision), "--confirm")
    for capability in (producer, consumer):
        assert step["capability"] == capability
        if capability == consumer:
            assert step["recorded_outputs"][key] == "current"
        assert run("inputs", "--capability", consumer)["mode"] == "active-map"
        data = {"outputs": {name: "current" for name in step["required_outputs"]},
                "checks": [{"name": name, "status": status, "evidence": "Fixture"} for name in step["checks"]]}
        step = run("step", "--map-id", step["map_id"], "--capability", capability, "--step-json", json.dumps(data))
    assert step["mode"] == "completed"
    saved = run("inputs", "--capability", consumer)["recorded_outputs"]
    assert saved == ({key: "current"} if status == "pass" else {})
