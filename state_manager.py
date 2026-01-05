import json
import os

STATE_FILE = "pipeline_state.json"

def _load_state():
    if not os.path.exists(STATE_FILE):
        return {}
    with open(STATE_FILE, "r") as f:
        return json.load(f)

def _save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)

def get_last_completed_stage():
    return _load_state().get("last_completed_stage")

def get_last_failed_stage():
    return _load_state().get("last_failed_stage")

def set_stage_success(stage_name):
    state = _load_state()
    state["last_completed_stage"] = stage_name
    state["last_failed_stage"] = None
    _save_state(state)

def set_stage_failed(stage_name):
    state = _load_state()
    state["last_failed_stage"] = stage_name
    _save_state(state)
