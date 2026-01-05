import yaml
from executor import execute_stage
from state_manager import (
    get_last_completed_stage,
    set_stage_success,
    set_stage_failed
)

def load_pipeline():
    with open("pipeline.yaml", "r") as f:
        return yaml.safe_load(f)

def run_pipeline():
    pipeline = load_pipeline()
    stages = pipeline["stages"]

    last_done = get_last_completed_stage()
    skip = True if last_done else False

    for stage in stages:
        stage_name = stage["name"]

        if skip:
            if stage_name == last_done:
                skip = False
            continue

        print(f"\n=== RUNNING STAGE: {stage_name} ===")

        try:
            execute_stage(stage_name)
            print(f"✔ STAGE SUCCESS: {stage_name}")
            set_stage_success(stage_name)

        except Exception as e:
            print(f"✖ STAGE FAILED: {stage_name}")
            print(f"ERROR: {e}")
            set_stage_failed(stage_name)
            print("\nPipeline stopped due to failure.")
            break
