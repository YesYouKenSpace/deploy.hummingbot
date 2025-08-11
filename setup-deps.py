#!/usr/bin/env python3
import os
import subprocess
import sys
from pathlib import Path

def run_command(command, cwd=None):
    """Run a shell command and return success status"""
    try:
        result = subprocess.run(command, shell=True, check=True, 
                              capture_output=True, text=True, cwd=cwd)
        print(f"✓ {command}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed: {command}")
        print(f"Error: {e.stderr}")
        return False

def clone_dependency(repo_url, target_dir):
    """Clone a git repository into the target directory if it doesn't exist"""
    if os.path.exists(target_dir):
        print(f"Directory {target_dir} already exists, skipping clone")
        return True
    
    print(f"Cloning {repo_url} into {target_dir}")
    return run_command(f"git clone {repo_url} {target_dir}")

def main():
    # Create .deps directory if it doesn't exist
    deps_dir = Path(".deps")
    deps_dir.mkdir(exist_ok=True)
    
    # List of dependencies - add your repositories here
    dependencies = [
        ("git@github.com:YesYouKenSpace/hummingbot.hummingbot.internal.git", "core"),
        ("git@github.com:YesYouKenSpace/dashboard.hummingbot.internal.git", "dashboard"),
        ("git@github.com:YesYouKenSpace/backend-api.hummingbot.internal.git", "backend-api"),
    ]
    
    print("Setting up dependencies...")
    
    success_count = 0
    total_count = len(dependencies)
    
    for repo_url, target_dir in dependencies:
        target_dir = deps_dir.joinpath(target_dir)
        if clone_dependency(repo_url, target_dir):
            success_count += 1
    
    if total_count == 0:
        print("No dependencies configured. Add repositories to the dependencies list in setup.py")
    else:
        print(f"\nSetup complete: {success_count}/{total_count} dependencies successfully cloned")
    
    if success_count == total_count:
        return 0
    else:
        return 1

if __name__ == "__main__":
    sys.exit(main())
