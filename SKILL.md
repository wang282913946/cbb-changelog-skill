# CHANGELOG Generator Skill

Generate a structured CHANGELOG.md from git history.

## Usage

Run either:
- `/generate-changelog` — if you have slash commands enabled
- `python changelog_skill.py` — standalone script
- `bash changelog.sh` — bash wrapper

## How It Works

1. Finds the latest git tag (e.g., `v1.2.0`)
2. Gets all commits since that tag
3. Categorizes each commit by conventional commit prefix:
   - `feat` → Added
   - `fix` → Fixed
   - `perf` → Changed (performance improvements)
   - `refactor` → Changed (code restructuring)
   - `docs` → Changed (documentation)
   - `style` → Changed (formatting)
   - `test` → Changed (tests)
   - `chore` → Changed (maintenance)
   - `revert` → Removed (reverted changes)
   - Unmatched → Other
4. Outputs a properly formatted CHANGELOG.md

## Conventions

- Uses conventional commits format (`type: description`)
- Tags should follow semver: `v1.0.0`, `v1.1.0`, etc.
- If no tags exist, uses the full history
- Groups by category, then alphabetically within each

## Output Format

```markdown
# Changelog

## [v1.1.0] - 2026-06-19

### Added
- feat: new feature description
- feat: another feature

### Fixed
- fix: bug fix description

### Changed
- refactor: code restructuring
- docs: documentation update

### Removed
- revert: reverted feature
```
