#!/usr/bin/env python3
"""
CHANGELOG Generator — generates structured CHANGELOG.md from git history.

Usage:
    python changelog_skill.py [--output CHANGELOG.md] [--since-tag TAG]

Requirements:
    - git installed and accessible
    - Repository with conventional commits
    - Git tags for version tracking

Conventional Commits:
    feat:    → Added
    fix:     → Fixed
    perf:    → Changed (performance)
    refactor:→ Changed (code quality)
    docs:    → Changed (documentation)
    style:   → Changed (formatting)
    test:    → Changed (tests)
    chore:   → Changed (maintenance)
    revert:  → Removed
    breaking:→ Changed (breaking changes)
"""

import subprocess
import sys
import argparse
from datetime import datetime
from collections import defaultdict


def run_git(args):
    """Run a git command and return stdout."""
    result = subprocess.run(
        ["git"] + args,
        capture_output=True,
        text=True,
        encoding="utf-8"
    )
    if result.returncode != 0:
        return None
    return result.stdout.strip()


def get_latest_tag():
    """Get the most recent tag, or None if no tags exist."""
    output = run_git(["describe", "--tags", "--abbrev=0"])
    return output if output else None


def get_commits_since(tag=None):
    """Get commits since a given tag (or all commits if no tag)."""
    range_spec = f"{tag}..HEAD" if tag else "HEAD"
    output = run_git(["log", range_spec, "--pretty=format:%H|%s|%at"])
    if not output:
        return []
    
    commits = []
    for line in output.split("\n"):
        parts = line.split("|", 2)
        if len(parts) == 3:
            commits.append({
                "hash": parts[0],
                "message": parts[1],
                "timestamp": int(parts[2])
            })
    return commits


def categorize_commit(message):
    """Categorize a commit message into CHANGELOG sections."""
    msg_lower = message.lower().strip()
    
    # Extract type from conventional commit format
    # e.g., "feat: add login page" or "fix(auth): resolve token issue"
    type_match = None
    scope = ""
    
    # Match "type(scope): description" or "type: description"
    import re
    pattern = r'^(?:([^:]+):)?\s*(.*)$'
    m = re.match(pattern, msg_lower)
    if m:
        type_match = m.group(1)
        description = m.group(2).strip()
    else:
        description = msg_lower
    
    if not type_match:
        return "Other", description
    
    type_match = type_match.lower().strip()
    
    categories = {
        "feat": "Added",
        "feature": "Added",
        "new": "Added",
        "implement": "Added",
        "init": "Added",
        "add": "Added",
        
        "fix": "Fixed",
        "bug": "Fixed",
        "patch": "Fixed",
        "resolve": "Fixed",
        "repair": "Fixed",
        "hotfix": "Fixed",
        
        "perf": "Performance",
        "optimization": "Performance",
        "optimize": "Performance",
        "speed": "Performance",
        
        "breaking": "Breaking Changes",
        "break": "Breaking Changes",
        "api": "Breaking Changes",
        
        "revert": "Removed",
        "remove": "Removed",
        "delete": "Removed",
        "drop": "Removed",
        
        "refactor": "Changed",
        "change": "Changed",
        "update": "Changed",
        "modify": "Changed",
        "improve": "Changed",
        
        "docs": "Documentation",
        "doc": "Documentation",
        "readme": "Documentation",
        "wiki": "Documentation",
        
        "style": "Styling",
        "format": "Styling",
        "lint": "Styling",
        
        "test": "Testing",
        "spec": "Testing",
        
        "chore": "Maintenance",
        "build": "Maintenance",
        "ci": "Maintenance",
        "deps": "Maintenance",
        "dependency": "Maintenance",
        "upgrade": "Maintenance",
        "bump": "Maintenance",
    }
    
    category = categories.get(type_match, "Other")
    return category, description


def generate_changelog(commits, since_tag=None):
    """Generate a structured CHANGELOG from commits."""
    if not commits:
        return "# Changelog\n\n## No commits found.\n"
    
    # Group by category
    groups = defaultdict(list)
    for commit in commits:
        category, description = categorize_commit(commit["message"])
        groups[category].append(description)
    
    # Define display order
    order = [
        "Breaking Changes",
        "Added",
        "Performance",
        "Changed",
        "Fixed",
        "Removed",
        "Documentation",
        "Styling",
        "Testing",
        "Maintenance",
        "Other"
    ]
    
    # Build changelog
    date = datetime.now().strftime("%Y-%m-%d")
    tag_display = f"[{since_tag.lstrip('v')}]" if since_tag else "(latest)"
    
    lines = [
        "# Changelog",
        "",
        f"## {tag_display} — {date}",
        ""
    ]
    
    for cat in order:
        if cat in groups:
            lines.append(f"### {cat}")
            lines.append("")
            for desc in sorted(groups[cat]):
                lines.append(f"- {desc}")
            lines.append("")
    
    # Include any uncategorized groups
    for cat, descs in sorted(groups.items()):
        if cat not in order:
            lines.append(f"### {cat}")
            lines.append("")
            for desc in sorted(descs):
                lines.append(f"- {desc}")
            lines.append("")
    
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Generate a structured CHANGELOG.md from git history."
    )
    parser.add_argument(
        "--output", "-o",
        default="CHANGELOG.md",
        help="Output file path (default: CHANGELOG.md)"
    )
    parser.add_argument(
        "--since-tag", "-s",
        default=None,
        help="Generate changelog since this tag (default: latest tag or all history)"
    )
    args = parser.parse_args()
    
    # Get commits
    commits = get_commits_since(args.since_tag)
    
    if not commits:
        print("No commits found.")
        sys.exit(1)
    
    print(f"Found {len(commits)} commit(s).")
    
    # Generate and write changelog
    changelog = generate_changelog(commits, args.since_tag)
    
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(changelog)
    
    print(f"Wrote CHANGELOG to {args.output}")
    
    # Also print preview
    print("\n--- Preview ---")
    print(changelog)


if __name__ == "__main__":
    main()
