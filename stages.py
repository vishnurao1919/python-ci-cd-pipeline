import os
from utils import run_command

REPO_URL = "https://github.com/spring-projects/spring-petclinic.git"
PROJECT_DIR = "workdir/projects/petclinic"


def preflight():
    print("Running preflight checks")
    run_command("git --version")
    run_command("docker --version")

def clone_code():
    print("Cloning repository")
    if os.path.exists(PROJECT_DIR):
        print("Repo exists, skipping clone")
    else:
        run_command(f"git clone {REPO_URL} {PROJECT_DIR}")

def docker_build():
    print("Building Docker image")
    run_command("docker build -t petclinic:1.0 .", cwd=PROJECT_DIR)

def manual_approval():
    print("\n=== MANUAL APPROVAL REQUIRED ===")
    choice = input("Approve deployment? (yes/no): ").strip().lower()
    if choice != "yes":
        print("Deployment not approved. Pipeline paused.")
        exit(0)
    print("Deployment approved.")

def docker_run():
    print("Running Docker container")
    run_command("docker rm -f petclinic-app")
    run_command(
        "docker run -d -p 8080:8080 --name petclinic-app petclinic:1.0"
    )
