# CHANGELOG Generator Skill

> Generate a structured `CHANGELOG.md` from git history. **$50 Bounty** — [Issue #1](https://github.com/claude-builders-bounty/claude-builders-bounty/issues/1)

## Quick Start (3 Steps)

```bash
# 1. Clone or copy the skill files
git clone https://github.com/wang282913946/cbb-changelog-skill.git
cd cbb-changelog-skill

# 2. Install (just Python 3.7+, no pip packages needed)
# No dependencies required!

# 3. Generate changelog
python changelog_skill.py                    # Full history
python changelog_skill.py --since-tag v1.0.0 # Since specific tag
python changelog_skill.py --output NEWS.md   # Custom output file
```

## Usage

### Command Line

```bash
python changelog_skill.py [--output FILE] [--since-tag TAG]
```

| Flag | Description | Default |
|------|-------------|---------|
| `--output`, `-o` | Output file path | `CHANGELOG.md` |
| `--since-tag`, `-s` | Generate since this tag | Latest tag or all history |

### Claude Code Slash Command

Add this to your `.claude/settings.json` or use directly:

```
/generate-changelog
```

This runs `python changelog_skill.py` automatically.

### Bash Wrapper

```bash
bash changelog.sh --since-tag v2.0.0
```

## How It Works

1. **Finds the latest git tag** (e.g., `v1.2.0`)
2. **Gets all commits** since that tag (or full history if no tags)
3. **Categorizes** each commit by conventional commit prefix:
   - `feat` → Added
   - `fix` → Fixed
   - `perf` → Performance
   - `docs` → Documentation
   - `refactor` → Changed
   - `chore` → Maintenance
   - `revert` → Removed
   - ...and 20+ more mappings
4. **Outputs** a properly formatted `CHANGELOG.md`

## Sample Output

```markdown
# Changelog

## [0.1.0] — 2026-06-19

### Added
- add new section
- implement login flow

### Fixed
- resolve typo in docs
- fix authentication bug

### Performance
- optimize startup sequence

### Documentation
- update readme with features
```

## Conventions

- Uses **conventional commits** format (`type: description`)
- Tags should follow **semver**: `v1.0.0`, `v1.1.0`, etc.
- If no tags exist, uses the **full git history**
- Groups by category, then **alphabetically** within each

## File Structure

```
├── SKILL.md              # Claude Code skill definition
├── changelog_skill.py    # Main Python script (no deps)
├── changelog.sh          # Bash wrapper
├── README.md             # This file
└── sample-output.md      # Example output
```

## Requirements

- Python 3.7+ (uses only stdlib: `subprocess`, `argparse`, `datetime`, `collections`, `re`)
- Git installed and accessible
- Repository with conventional commits

## License

MIT — Free for any use.
