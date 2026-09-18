# Developer tools — not required to play

GAME is the standalone campaign workspace. DOCS and TEST_REPORTS are separate reading material. This directory contains tests and packaging code, not another memory system.

From the repository root, with Python 3.10+ and Git:

```sh
python -B GAME/TOOLS/validate.py --root GAME
python -B DEV/run_tests.py
python -B DEV/test_distribution.py
python -B TEST_REPORTS/2026-09-11-synthetic-campaign/verify_published.py
# Commit the intended tree before packaging:
python -B DEV/package_game.py
```

`package_game.py` reads only the committed GAME subtree and the explicit `game_files.json` inventory. It rejects missing/extra game paths, links, tracked working changes and nonempty campaign templates; verifies exact extracted bytes; then runs the extracted game's own validator. Existing output is never overwritten: choose another `--output-dir` when needed. Untracked private material cannot enter a Git-based package.

The outputs are a game-only ZIP, a SHA-256 file and an exact-file manifest in `.release/`. The source version is `GAME/VERSION`. Only the game folder's contents enter the ZIP. Both licenses remain included.

## Why the test runner assembles a temporary fixture

The existing regression suites predate the repository split and use paths such as `TOOLS/test_validate.py` and root-level explanatory documents. `run_tests.py` copies the actual GAME, DOCS and DEV sources to a disposable flat-layout fixture, following `legacy_map.json`, and runs those suites sequentially. It does not reword game rules, supply model answers or modify a campaign. This avoids maintaining duplicate runtime code or shipping test files to players.

`test_distribution.py` separately tests the real new layout, standalone GAME validation and the actual game-only packager. That separate check is necessary: success in an assembled developer fixture alone would not prove that the smaller download works. `TOOLS/package_release.py` is retained here for the historical packaging regressions and shared safety routines; the current publishing entry point is `DEV/package_game.py`.

`game_files.json` is a reviewed allowlist, not an automatically expanding selection. When adding a genuine operating file, update it deliberately and review why it belongs in the playable package. Never add a live PC, setting module, archive body, capture or audit result to that list.

## Releases

The distribution workflow runs when a push to `main` changes `GAME/VERSION` or the release workflow, or when manually dispatched on `main`. It reads GAME/VERSION, runs tests and builds the standalone kit. It uses `game-v<version>` first, then `-r2`, `-r3` and so on when an earlier tag has different GAME bytes. A matching published tree is verified and reused; existing tags/assets are never replaced. `_Game.zip`, checksum and manifest filenames retain the software version. Its GitHub token needs `contents: write` only in the release job. Notes link to the version's changes at the exact source commit. The homepage's current download link must match the selected distribution revision; ordinary GAME edits alone do not automatically publish.

The earlier repository reorganization kept v0.9.6. The current game release remains v0.9.8, with distribution revision `game-v0.9.8-r2` and the same playable asset name `RPG_OS_v0.9.8_Game.zip`. This separate revision preserves the original tag and assets; it does not change GAME/VERSION or the extracted folder name. A new software version must update GAME/VERSION, matching documentation and the release-note entry in `legacy_map.json` used by historical-layout tests. Source commits, byte integrity, simulated regression coverage and real play observations remain separate claims.

Code and automation are [MIT licensed](LICENSE). See the [contribution guide](../DOCS/CONTRIBUTING.md) for evidence standards.
