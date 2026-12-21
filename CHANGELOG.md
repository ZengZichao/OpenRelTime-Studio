# Changelog

**Language: English** · [简体中文](CHANGELOG-zh.md)

All notable changes to **OpenRelTime Studio** are documented here. The format
follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), the versioning
follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## 0.1.4 — 2026-12-21

Version-metadata and documentation corrections for the 0.1.3 release; no
behaviour change.

### Fixed

- `openreltime_studio.__version__` now matches `pyproject.toml` (0.1.4), so the
  About dialog and exporters report the release that is actually installed.
- Version references in the user-guide headers, README citation paragraphs,
  security policy, engine-install hints and test documentation now match Studio
  0.1.4 and engine 0.1.2. The documentation-hygiene test cross-checks
  `__version__` and the manual version headers against `pyproject.toml` and
  `ENGINE_REF`, and the README citation paragraph no longer hard-codes a
  version record DOI.

## 0.1.3 — 2026-12-21

Cross-platform polish, PyPI alignment and documentation normalisation; no
algorithm change and no data-format change. The frozen bundles embed engine
`openreltime` v0.1.2.

### Added

- Prebuilt Windows (x64) and Linux (x86_64) standalone bundles alongside the
  macOS (Apple silicon) `.app`; the PyInstaller spec now builds a plain
  executable directory on non-macOS platforms and embeds `icon.ico` in the
  Windows executable. CI builds and `--self-check`s a frozen bundle on all
  three platforms.
- The export step now also writes `run_reltime.cmd`, a native `cmd.exe`
  replay script (`chcp 65001`, `cd /d "%~dp0"`, fail-fast per command)
  equivalent to `run_reltime.sh`.
- `Operating System :: POSIX :: Linux` classifier: macOS, Windows and Linux
  are now all declared desktop targets.

### Changed

- Documentation normalisation: install instructions now point at the current
  release assets (Studio v0.1.3, engine v0.1.2) and note that `openreltime` is
  published on PyPI while Studio is still distributed only through GitHub
  releases; the platform section, the contributor guide, the security policy
  and the user guide's developer notes were brought in line with the measured
  155-test suite and the completed Windows CI row; the documentation index
  once again lists every root document; both READMEs share the same badge row,
  platform row and documentation links; and the sdist now includes
  `CONTRIBUTING.md` and `SECURITY.md`.

## 0.1.2 — 2026-10-25

Seven interface fixes from the first round of real use; no engine change, no
algorithm change, no data-format change. The macOS bundle embeds the same
engine pin as 0.1.1 (`ENGINE_REF = v0.1.1`).

### Changed

- `docs/testing.md` / `docs/testing-zh.md`: the test-suite inventory lists the
  eighth file (`test_ui_layout_fixes.py`, 11 tests) and the measured numbers of
  all five configurations were refreshed (155 collected; 152 / 102 / 40 / 26
  passed in the (a) / (a2) / (c) / (d) configurations).

### Fixed

- The left-panel analysis tabs (RRF / Calibration / CI / CorrTest / ddBD) no
  longer show a large blank stretch between their parameter group and the
  export group. `QTabWidget` sized itself to its tallest page (the
  calibration tab) and its `heightForWidth` leaked that page's height to the
  outer layout, so the four short tabs were stretched — and stayed stretched
  once the calibration tab had been visited. The new
  `CurrentHeightTabWidget` derives every vertical hint (`sizeHint`,
  `minimumSizeHint`, `heightForWidth`) from the current page and drops the
  `Expanding` vertical policy, so the export group always sits directly
  under the active tab.
- The node table's columns are draggable again: the header used
  `ResizeToContents`, which retakes control of column widths on every fill,
  so the divider could not be dragged. Columns are now `Interactive` — they
  start content-fitted and belong to the user afterwards; re-fitting only
  happens when the column set actually changes (e.g. switching result
  types), not on cosmetic refills such as toggling rate colouring.
- Clicking a node on the tree canvas now leaves a visible mark: a hollow
  accent ring on the picked node, distinct from the solid calibration mark.
  The ring survives theme and language switches (they replot the whole
  tree) and is cleared once the calibration list changes, when the added
  node takes over the solid mark.
- The dock icon was visibly larger than every other app's: the packaged
  bitmaps (`icon.png` / `icon.icns`) were rendered full-bleed while the
  macOS icon grid expects the body to cover about 80% of the canvas.
  Bundle bitmaps are now rendered at `MACOS_ICON_FILL` (0.88 on the SVG
  canvas, whose own margins put the body at ≈80%), vector-rendered at the
  final size so there is no resampling blur. Window icons are unchanged.
- Tests: parsing the bundled icon SVGs now goes through `defusedxml`
  (new dev extra) — the stdlib `ElementTree` accepts internal DTD entity
  expansion, which the security gate rejects even on first-party files.
  `test_docs_hygiene` also exempts in-checkout virtualenvs (`.venv*`) from
  the provenance scan, the same class as `dist` / `build`.

## 0.1.1 — 2026-10-08

### Added

- Repository maintenance scaffolding: a security policy (`SECURITY.md`),
  contribution guide (`CONTRIBUTING.md`), `CODEOWNERS`, issue and
  pull-request templates, and a tag-triggered release workflow
  (`.github/workflows/release.yml`) that builds the sdist/wheel and the
  frozen macOS `.app` bundle and attaches them to the release named after
  the tag.
- CI now type-checks with mypy, reports test coverage, caches pip downloads
  and reads the engine pin from a single `ENGINE_REF` variable shared in
  spirit with the release workflow (see the release checklist in
  `CONTRIBUTING.md`).

### Changed

- Repository settings: squash-only merges onto `main`, automatic deletion of
  merged head branches, and required status checks protecting `main`.
- Test collection is gated per test instead of per directory. The root
  `conftest.py` used to drop `openreltime_studio/tests` wholesale whenever
  PySide6 could not be imported, so an environment without the optional GUI
  binding reported `no tests collected` (exit code 5) and hid all 144 tests —
  including the 26 that need neither Qt nor the engine. Tests that construct Qt
  objects now carry a registered `requires_qt` marker and tests that reach the
  engine carry `requires_engine`; measured on this change: 144 collected and 141
  run with both dependencies, 98 run without PySide6, 40 without the engine, 26
  without either. `pytest` now also runs with `--strict-markers`.
- A missing `openreltime` engine is an explicit skip naming the failed import
  and the way to fix it, instead of four collection errors; every run that
  skips for a missing capability ends with a `gating:` line saying so.
- `openreltime_studio/tests/smoke_gui.py` is a manual off-screen script and is
  now kept out of collection twice over — `collect_ignore` plus an import guard
  in the file — so it can never be collected as zero tests and look green.
- Documentation: `docs/testing.md` / `docs/testing-zh.md` state what each of the
  seven test files covers, how many tests each holds, and which of them need the
  Qt binding or the engine.

### Fixed

- The suite no longer contradicts its own statement that the catalogue checks
  run on machines without PySide6: `test_i18n_catalogs.py` (9 tests),
  `test_docs_hygiene.py` (6) and the packaging checks in
  `test_bundled_example.py` now collect and pass with no GUI binding installed.

## 0.1.0 — 2026-09-29

OpenRelTime Studio is a native desktop application (PySide6, no browser
involved) for relative-rate molecular dating. It needs no terminal and carries
no algorithm of its own: every figure on screen is produced by the installed
`openreltime` distribution through its public Python API, called from the single
adapter layer `openreltime_studio/adapters/openreltime_adapter.py`, so a
session done in the GUI reproduces exactly on the command line. Requires
Python ≥ 3.10; distributed under GPL-3.0-or-later.

### Added

- **Tree input.** Newick and NEXUS timetrees, read in the background from
  **File ▸ Open tree file…** (`Ctrl+O`) or from the **Tree file** row of the
  **Import** group. The Import group also holds the reading settings that the
  engine consumes: outgroup (comma-separated, optional), file format
  (`newick` / `nexus`), polytomy handling (`error` / `random`) and outgroup
  check (`error` / `warn`); the format is detected from the extension and can be
  overridden by hand.

- **RRF dating.** Relative evolutionary rates and relative divergence times on
  the **RRF** tab, with the geometric or arithmetic mean, optional
  normalisation, and the rate-ratio guard (threshold 20, switchable off).

- **Interactive calibration.** Calibration points are placed by clicking an
  internal node on the tree and typing a lower and/or upper bound in Mya, with
  an optional density (`uniform`, `exponential`, `normal`, `lognormal`) and its
  `key=value;…` parameters; a point targeting a `taxon_set` is resolved to that
  clade's MRCA, and re-clicking a node replaces its point. Points can also be
  loaded from a TSV file. Absolute times come from the **Calibration** tab with
  either the `bounds` method or the replicated `effective` method (draw count
  2–100 000, default 10 000, with an optional fixed seed).

- **Confidence intervals.** Node-age intervals on the **CI** tab, plotted as
  error bars, at a confidence level of 0.95 (default), 0.90 or 0.99, with
  optional per-branch variances supplied as a TSV file and an optional site count
  (default 1 000); without a site count the interval carries only the
  rate-heterogeneity component and the tab says so.

- **CorrTest.** Rate autocorrelation across the tree — CorrScore, P-value band,
  ρ_s and ρ_ad with their decay — with sister-pair resampling, an optional fixed
  seed, and an optional anchor node and time.

- **ddBD.** The density-dependent birth–death diversification prior, measured by
  `SSE` or `KL`, with an optional anchor, drawn as a node-time histogram with the
  fitted density on the canvas.

- **Background workers, progress and cancellation.** Every stage above runs in a
  `QThread` (`openreltime_studio/workers/analysis_workers.py`), so the window
  stays responsive; calibration reports progress and can be cancelled, and a
  cancelled result is discarded rather than applied. Engine warnings are
  collected from the `openreltime` logger and shown in an in-window panel with a
  count badge.

- **Orientable rectangular tree canvas.** A time-scaled rectangular tree with
  branches coloured by rate, calibration markers and CI error bars, redrawn
  under **View ▸ Root position** with the root on the left (default), right, top
  or bottom — the time axis flips while the tick values stay true, tip labels
  stay on the tip side, and the current view is re-rendered without re-analysis.

- **Results view.** A read-only **Node table** of per-node results with
  translated headers, a summary line carrying the headline numbers of the last
  finished analysis (including the CorrTest and ddBD results), and a status bar
  that reports what happened and what is running.

- **Export.** **File ▸ Export results…** (`Ctrl+E`) writes into a chosen
  directory: the engine's result set under the fixed prefix `openreltime_result`
  (CSV tables, the NEXUS tree where one applies, and the JSON report, which for
  a calibration also records the tree path, calibration file, outgroup and
  reading settings), a 200 dpi PNG of whatever the canvas currently holds
  (`timetree.png`, `ci.png`, `corrtest.png` or `ddbd.png`), `calibrations.tsv`
  when the exported pipeline contains a calibration or CI step, and an
  executable `run_reltime.sh`.

- **Equivalent command line.** A panel that mirrors every step as the exact
  `openreltime` command, in pipeline order, with `--fmt`, `--resolve`,
  `--outgroup-check` and an absolute `-i` path spelled out; one click copies it,
  and the exported script replays the session on a cluster.

- **Bundled example.** **File ▸ Open Bundled Example…** (`Ctrl+I`) loads a
  24-taxon marsupial/monotreme time tree and three demo calibration points from
  inside the package (`openreltime_studio/examples/`), so the whole
  RRF → calibration → CI → CorrTest → ddBD → export workflow can be walked
  without any data of your own; the calibration bounds are illustrative
  placeholders, not published dates.

- **Full English / Chinese localisation.** Every menu, label, tooltip,
  placeholder, table header, status message, progress dialog and message box is
  resolved from per-namespace JSON catalogs (`locales/en`, `locales/zh`) and
  switches live under **View ▸ Language**, re-rendering dynamic text and
  repainting the canvas — no restart, no re-analysis.

- **Light and dark themes.** All colours are design tokens in `themes.py`
  (`LIGHT` / `DARK`), consumed by one shared stylesheet template and a matching
  `QPalette`; the canvas re-reads its colours at draw time, so branch colouring,
  calibration markers, CI error bars and the ddBD density plot stay legible in
  dark mode. Switched live under **View ▸ Theme**.

- **Remembered preferences.** Language, theme and root position, the last tree,
  calibration and export directories, and the window geometry are stored under
  `QSettings("OpenRelTime", "Studio")` and restored at start-up; the first
  launch is English + Light + root on left.

- **Vector application icon.** `resources/icons/OpenRelTime-Studio.svg` is the
  single source of truth, rasterised by `appicon.py` into a multi-size `QIcon`
  (16–512 px) through `QtSvg` with a `QPainter` fallback; a simplified
  `OpenRelTime-Studio-symbolic.svg` is selected automatically at 64 px and
  below, and `resources/make_icon.py` regenerates `icon.png` / `icon.icns`.

- **Quitting safety.** Closing the window while jobs are running asks first,
  with **No** as the default answer.

- **Translation gate.** `tools/check_i18n.py` and
  `openreltime_studio/tests/test_i18n_catalogs.py` fail the build on hard-coded
  Chinese UI literals, hard-coded colours outside `themes.py`, keys missing from
  either language, mismatched `{placeholders}`, and dead catalog entries.

- **Documentation.** A paired English / Chinese user guide
  ([usage-en.md](docs/usage-en.md) ·
  [usage-zh.md](docs/usage-zh.md)), this changelog, and
  [`THIRD-PARTY-NOTICES.md`](THIRD-PARTY-NOTICES.md), each with its Chinese
  counterpart.

- **Packaging.** `openreltime-studio --self-check`, a windowless check that the
  catalogs, the bundled example files and both icon variants all resolve inside
  the installed package; and the PyInstaller spec
  `openreltime_studio/resources/OpenRelTimeStudio.spec`, which bundles the
  bilingual catalogs, the icons and the example, forces `console=False` and sets
  the bundle identifier `org.openreltime.studio` to build a double-clickable
  macOS application.

- **Test suite.** Adapter, catalog, regression, localization, tree-orientation,
  bundled-example and docs-hygiene suites, runnable headless with
  `QT_QPA_PLATFORM=offscreen python -m pytest`, plus
  `openreltime_studio/tests/smoke_gui.py`, which drives the real window off
  screen through every stage.
