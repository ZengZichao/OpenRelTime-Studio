# OpenRelTime Studio

**Language: English** · [简体中文](README-zh.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23053174.svg)](https://doi.org/10.5281/zenodo.23053174)
[![CI](https://github.com/ZengZichao/OpenRelTime-Studio/actions/workflows/ci.yml/badge.svg)](https://github.com/ZengZichao/OpenRelTime-Studio/actions/workflows/ci.yml)
[![License: GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![ORCID](https://img.shields.io/badge/ORCID-0000--0001--6553--970X-a6ce39?logo=orcid&logoColor=white)](https://orcid.org/0000-0001-6553-970X)

**A native desktop application for relative-rate molecular dating.**
OpenRelTime Studio wraps the [OpenRelTime](https://github.com/ZengZichao/OpenRelTime)
engine in a point-and-click PySide6 interface, so researchers who do not write
code can run RRF dating, place calibrations by clicking on the tree, and export
reproducible results.

Every number comes from the installed `openreltime` distribution through its
public Python API — the GUI reimplements no algorithm, and the same engine code is
what the command line runs.

| | |
| --- | --- |
| Interface | 中文 / English, switched live from **View ▸ Language** |
| Tree direction | root on left / right / top / bottom from **View ▸ Root position** |
| Appearance | Light / Dark, switched live from **View ▸ Theme** |
| Icon | Hand-drawn vector SVG (full + small-size variant) |
| Built-in example | **File ▸ Open Bundled Example…** (`Ctrl+I`) — a 24-taxon tree plus demo calibrations, no data needed |
| Platforms | macOS 11+ (Apple-silicon bundle) · Windows x64 (bundle) · Linux x86_64 (bundle) · or the Python ≥ 3.10 wheel — see the [user guide](docs/usage-en.md) §2.3 |
| License | GPL-3.0-or-later |
| Python | ≥ 3.10 |

## Gallery

| English · Light | English · Dark |
| --- | --- |
| ![English light](docs/screenshots/studio-en-light.png) | ![English dark](docs/screenshots/studio-en-dark.png) |

| 简体中文 · 浅色 | 简体中文 · 深色 |
| --- | --- |
| ![Chinese light](docs/screenshots/studio-zh-light.png) | ![Chinese dark](docs/screenshots/studio-zh-dark.png) |

## Install

The engine `openreltime` is published on PyPI; Studio itself is not on a package
index yet, so install Studio from the files attached to its release.

**macOS, no Python required.** Download and unzip `OpenRelTimeStudio-v0.1.3-macOS-arm64.zip`
from the [release](https://github.com/ZengZichao/OpenRelTime-Studio/releases/tag/v0.1.3),
then drag `OpenRelTimeStudio.app` into *Applications*. The bundle is ad-hoc
signed and not notarised, so the first launch needs right-click → **Open** to
get past Gatekeeper.

**Windows and Linux, no Python required.** The same release attaches
`OpenRelTimeStudio-v0.1.3-Windows-x64.zip` (unzip, run
`OpenRelTimeStudio\OpenRelTimeStudio.exe`) and
`OpenRelTimeStudio-v0.1.3-Linux-x86_64.tar.gz` (extract, run
`OpenRelTimeStudio/OpenRelTimeStudio` in a graphical session).

**Any platform, from Python.** One command installs Studio's wheel together with
the engine. `[plot]` is what brings in matplotlib; PySide6 comes with Studio:

```bash
pip install \
  "openreltime[plot]==0.1.2" \
  "OpenRelTime-Studio @ https://github.com/ZengZichao/OpenRelTime-Studio/releases/download/v0.1.3/openreltime_studio-0.1.3-py3-none-any.whl"
```

> **Distribution.** The engine half also exists as a pinned release wheel:
> `openreltime[plot] @ https://github.com/ZengZichao/OpenRelTime/releases/download/v0.1.2/openreltime-0.1.2-py3-none-any.whl`
> — use either form, and pin the engine when a study must stay reproducible.
> Studio's own wheel ships only from its GitHub release (there is no index
> release yet); bump the version here and in `pyproject.toml` together when you
> move to a newer release, since analysis behaviour belongs to the engine. In a
> conda or micromamba environment, activate the target environment first and
> prefer `python -m pip`. To work offline, install from source (see
> *Development* below).

## Run

```bash
openreltime-studio          # or: python -m openreltime_studio
```

**Try it in thirty seconds:** press `Ctrl+I` (or *File ▸ Open Bundled Example…*).
Studio loads a 24-taxon marsupial/monotreme tree together with three demo
calibration points; press **▶ Run RRF analysis** and the tree, the node table and
the equivalent CLI panel all fill in. The example ships inside the package, so it
works in the frozen `.app` too — and its calibration bounds are illustrative
placeholders, not published dates.

![Bundled example loaded and analysed](docs/screenshots/example-loaded.png)

## What you can do

| Module | Purpose |
| --- | --- |
| **RRF** | Relative evolutionary rates and relative divergence times (geometric or arithmetic mean, optional normalisation, rate-ratio guard) |
| **Calibration** | Add calibration points by clicking nodes on the tree, or load a TSV file; `bounds` or `effective` (replicated) method |
| **CI** | Confidence intervals for node ages, with optional per-branch variances |
| **CorrTest** | Rate autocorrelation across the tree (ρ_s, ρ_ad and their decay) |
| **ddBD** | Density-dependent birth–death diversification prior |
| **Export** | CSV / NEXUS / JSON / PNG plus replayable `run_reltime.sh` and `run_reltime.cmd` scripts of the equivalent CLI commands |

Interactive calibration is the reason the GUI exists: click a node, type a
bound, see the marker on the tree. The equivalent-CLI panel shows the exact
commands for what you did, so any session can be reproduced on the command line
or on a cluster.

## Language and theme

* **View ▸ Language** — English / 简体中文; **View ▸ Theme** — Light / Dark.
* Both apply immediately to the whole window, including the matplotlib tree
  canvas; no restart is needed.
* Your choice is remembered between sessions (Qt `QSettings`, organisation
  `OpenRelTime`, application `Studio`). The first launch is English + Light.
* **View ▸ Root position** turns the tree around — root on the left (default),
  right, top or bottom. The time axis flips while the tick values stay true, and
  tip labels always move to the side nearest the tips.
* Interface text lives in per-namespace JSON catalogs under
  `openreltime_studio/locales/{en,zh}/`, so adding a language does not require
  touching widget code.
* The application icon is hand-drawn vector art: a time-scaled tree sweeping out
  of an amber calibration ring, its two clades coloured by rate, isochrone arcs
  behind the tips. Two variants ship
  (`OpenRelTime-Studio.svg` for ≥ 65 px, `OpenRelTime-Studio-symbolic.svg` for
  ≤ 64 px, where the full drawing would smear); `.png`, `.icns` and `.ico` are
  rasterised from them by `openreltime_studio/resources/make_icon.py`.

## Building a standalone app

Prebuilt bundles for macOS (Apple silicon), Windows (x64) and Linux (x86_64)
are attached to every release (*Install* above). To build one yourself from
this checkout:

```bash
python -m pip install "openreltime[plot]"
python -m pip install -e .
python -m pip install pyinstaller
pyinstaller openreltime_studio/resources/OpenRelTimeStudio.spec
```

Produces `dist/OpenRelTimeStudio.app` on macOS and `dist/OpenRelTimeStudio/`
(an executable directory) on Windows and Linux — double-click (or run the
binary), no Python install required for the end user. `dist/` is build output
and is not committed; the bundles are published as release attachments.

## Documentation

* [User guide (English)](docs/usage-en.md) · [用户手册（简体中文）](docs/usage-zh.md)
* [Documentation index](docs/README.md)
* [Test-suite inventory](docs/testing.md) · [测试套件说明（简体中文）](docs/testing-zh.md)
* [Changelog (English)](CHANGELOG.md) · [版本记录（简体中文）](CHANGELOG-zh.md)
* [Contributing](CONTRIBUTING.md) · [Security policy](SECURITY.md)
* Engine documentation and methods: <https://github.com/ZengZichao/OpenRelTime/tree/main/docs>

## Development

```bash
git clone https://github.com/ZengZichao/OpenRelTime-Studio.git
cd OpenRelTime-Studio
python -m pip install "openreltime[plot]"
python -m pip install -e ".[dev]"

QT_QPA_PLATFORM=offscreen python -m pytest      # headless GUI + adapter suite
python tools/check_i18n.py                      # bilingual catalog / theme-token gate
```

The suite is **155 tests in eight files**, and only 19 of them are adapter
tests; the rest check packaging and bundled resources, documentation hygiene,
the bilingual catalogues, the logic behind the interface, tree-layout geometry,
interface-layout contracts and the live interface itself.
[docs/testing.md](docs/testing.md) gives the file-by-file inventory, the markers
that gate each test on the Qt binding and on the engine, and the counts measured
on machines with and without them ([简体中文](docs/testing-zh.md)).

Those 155 tests gate the **front end** — adapter wiring, packaging, localisation,
documentation hygiene and tree-layout geometry. They re-run no comparison against
the engine's golden files or validation gates, which live in the engine repository.
CI installs the engine from its development branch, so an engine commit that breaks
the adapter fails here rather than after a release.

`tools/check_i18n.py` enforces the rules that keep the interface bilingual: no
hard-coded Chinese string literals in widget code, no hard-coded colours outside
`themes.py`, every referenced key present in both languages, no dead catalog
entries. It can also be pointed at individual files during a change.

## Relationship to OpenRelTime

OpenRelTime Studio is a separate project that **depends on** the OpenRelTime
engine and declares it as an install requirement. It carries no copy of the
engine's source, and it calls only the engine's documented public API; if the
engine changes that API, Studio's adapter layer
(`openreltime_studio/adapters/`) is the single place that has to follow.

## License and citation

Distributed under GPL-3.0-or-later, matching the engine. See
[`LICENSE`](LICENSE), [`THIRD-PARTY-NOTICES.md`](THIRD-PARTY-NOTICES.md)
([中文](THIRD-PARTY-NOTICES-zh.md)) and [`CITATION.cff`](CITATION.cff).
Every tagged release is archived on Zenodo under the concept DOI
[10.5281/zenodo.23053174](https://doi.org/10.5281/zenodo.23053174); the v0.1.2
version record is
[10.5281/zenodo.23644085](https://doi.org/10.5281/zenodo.23644085).
`pyproject.toml` and `CITATION.cff` are at **0.1.2**, and `CITATION.cff`
carries the DOI of that release's Zenodo version record.

## Authors

曾子超 (Zichao Zeng) · [zengzichao@sjtu.edu.cn](mailto:zengzichao@sjtu.edu.cn) ·
[ORCID 0000-0001-6553-970X](https://orcid.org/0000-0001-6553-970X)
