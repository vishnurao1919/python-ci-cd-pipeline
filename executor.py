from stages import (
    preflight,
    clone_code,
    docker_build,
    manual_approval,
    docker_run
)

STAGE_MAP = {
    "preflight": preflight,
    "clone_code": clone_code,      # ✅ MUST BE THIS
    "docker_build": docker_build,
    "manual_approval": manual_approval,
    "docker_run": docker_run
}

def execute_stage(stage_name):
    if stage_name not in STAGE_MAP:
        raise Exception(f"Unknown stage: {stage_name}")

    STAGE_MAP[stage_name]()
