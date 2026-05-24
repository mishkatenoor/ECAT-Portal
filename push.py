#!/usr/bin/env python3
"""
Git push script for ECAT Portal to GitHub.
Run this from d:\ECAT Project\ecat-portal directory.
"""
import subprocess
import os
import sys

repo_dir = r"d:\ECAT Project\ecat-portal"
os.chdir(repo_dir)

commands = [
    ("Git Status", ["git", "status"]),
    ("Add All Files", ["git", "add", "-A"]),
    ("Commit Changes", ["git", "commit", "-m", "UI: responsive layout and footer fixes (mobile)"]),
    ("Get Current Branch", ["git", "rev-parse", "--abbrev-ref", "HEAD"]),
    ("Remove Old Remote", ["git", "remote", "remove", "origin"]),
    ("Add GitHub Origin", ["git", "remote", "add", "origin", "https://github.com/mishkatenoor/ECAT-Portal.git"]),
    ("Push to GitHub", ["git", "push", "-u", "origin", "HEAD"]),
]

for name, cmd in commands:
    print(f"\n{'='*60}")
    print(f"► {name}")
    print(f"{'='*60}")
    try:
        result = subprocess.run(cmd, capture_output=True, text=True)
        print(result.stdout)
        if result.stderr and result.returncode != 0:
            print("STDERR:", result.stderr)
        if result.returncode != 0 and "everything up-to-date" not in result.stderr.lower():
            print(f"⚠ Command exited with code {result.returncode}")
    except Exception as e:
        print(f"ERROR: {e}")

print(f"\n{'='*60}")
print("✓ Complete!")
print(f"{'='*60}")
