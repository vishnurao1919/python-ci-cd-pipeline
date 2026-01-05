import subprocess

def run_command(command, cwd=None):
    print(f">>> {command}")
    result = subprocess.run(
        command,
        shell=True,
        cwd=cwd
    )
    if result.returncode != 0:
        raise Exception(f"Command failed: {command}")
