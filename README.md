# Apocalyptics

[Open the offline library](#quick-start) · [Find the content](#repository-layout) · [Review design choices](#design-principles)

**An offline library for preserving human knowledge and rebuilding capability after a large-scale disruptive event** — a severe geomagnetic storm (Carrington-class), a wide-area grid failure, pandemic, or any scenario where power, communications, and modern supply chains are unavailable for months or years.

![Apocalyptics quick reference showing how to build a local index](docs/previews/quick-reference.jpg)

*Quick reference · Save [the interactive guide](docs/previews/guide.html) and open it locally to copy the example. Follow the setup steps below first.*

## Build a small offline library

```mermaid
flowchart LR
    A["Local notes"] --> B["Build index"] --> C["Open library"]
    C --> D["Check offline"]
    style A fill:#16324f,stroke:#16324f,color:#fff
    style C fill:#d1fae5,stroke:#0f766e,color:#134e4a
```

Run `python3 tools/build_index.py --incremental` from the repository root. Open `site/index.html`, go offline and follow a link to a local note. Use the dry run below to estimate additional downloads.

This repository is the *seed* of that library. It contains:

- **Curated written knowledge** (`library/`) — practical, self-contained reference notes organized from immediate survival up through rebuilding industry and computing.
- **Acquisition manifests and scripts** (`acquire/`) — reproducible instructions and tooling to download large offline archives (Kiwix/ZIM, Project Gutenberg, medical and engineering references) onto durable media.
- **Physical-storage checklists** (`checklists/`) — what to print, what media to use, how to build shielded caches, and how to distribute them geographically.
- **Preservation and recovery standards** (`docs/`) — media risk, language bridging, cache design, provenance, validation, and capability dependencies.
- **Technical recovery chapters** (`library/05-energy-and-power/` through `library/09-rebuilding-society/`) — safe, staged guidance for restoring energy, communications, measurement, manufacturing, computing, and education.
- **A research paper and release material** (`paper/`) — the architecture, threat model, validation plan, and implementation rationale in citable form.
- **An offline index builder** (`tools/build_index.py`) — turns the whole library into a static, browsable HTML site that needs no internet, no server, and no database.

## Design principles

1. **Redundancy over invulnerability.** No single medium, copy, or location is trusted. Store the same knowledge digitally, in print, and in multiple places (see `docs/threat-model.md`).
2. **Graceful degradation.** The library is useful at every level of surviving technology — from a working laptop, down to a stack of printed paper and a person who can read.
3. **Offline-first, plain formats.** Markdown and static HTML. No proprietary formats, no cloud dependencies, no build step required to *read* it.
4. **Verifiable.** Everything downloaded is checksummed (`acquire/verify.sh`) so archives can be validated years later.
5. **Legal and constructive.** This library is about *preservation and recovery*. It does not include instructions for building weapons or causing harm.

## Quick start

```bash
# 1. Read the library as plain text/markdown right now
ls library/

# 2. Build an offline browsable website from it
python3 tools/build_index.py --incremental  # writes to ./site/index.html and reuses unchanged pages
xdg-open site/index.html              # or open it in any browser, no server needed

# 3. Plan your large offline archives (Wikipedia, Gutenberg, medical refs...)
less acquire/manifest.md

# 4. When you have bandwidth + storage, fetch them
bash acquire/download.sh --dry-run    # see what it would do
bash acquire/download.sh              # actually download (needs disk space)
bash acquire/verify.sh                # checksum everything afterward
```

## Repository layout

```
apocalyptics/
├── README.md                  You are here
├── docs/                      How the system works and how to maintain it
│   ├── how-to-use.md
│   ├── threat-model.md
│   ├── storage-media.md
│   ├── maintenance.md
│   ├── preservation-standard.md
│   ├── media-risk-register.md
│   ├── language-bridge.md
│   ├── cache-specification.md
│   ├── authenticity-and-manifests.md
│   └── testing-and-validation.md
├── library/                   The written knowledge, in reading order
│   ├── 00-index.md
│   ├── 01-immediate-survival/
│   ├── 02-water-and-sanitation/
│   ├── 03-food-and-agriculture/
│   ├── 04-health-and-medicine/
│   ├── 05-energy-and-power/
│   ├── 06-communications/
│   ├── 07-tools-and-manufacturing/
│   ├── 08-knowledge-and-computing/
│   └── 09-rebuilding-society/
├── acquire/                   Get the big external archives
│   ├── manifest.md
│   ├── download.sh
│   └── verify.sh
├── checklists/                Physical preparation
│   ├── printed-library.md
│   ├── shielded-storage.md
│   └── distributed-caches.md
├── tools/
│   └── build_index.py         Generate the offline HTML site
└── paper/                     Research paper and release metadata
```

Operational validation is dependency-free and read-only:

```bash
python3 tools/validate_operations.py --json
python3 tools/build_index.py --check
```

The validator checks repository shape, local Markdown links, acquisition
metadata, and machine-readable recovery-drill records. GitHub Actions runs the
same checks plus shell syntax checks on every push and pull request. See
[`docs/operations-lifecycle.md`](docs/operations-lifecycle.md) for readiness,
recovery targets, and corrective-action expectations.

## What this is and isn't

This is a **starting framework with real, usable content** — enough to be immediately valuable and to grow. It is not a claim to contain *all* human knowledge; the `acquire/` manifests point at the massive external corpora (Wikipedia, Gutenberg, medical and engineering libraries) that you copy onto durable media to complete the collection.

Contributions, corrections, and additional reference notes are welcome. Keep everything in open, plain-text formats.

## License

MIT — see [LICENSE](LICENSE). The curated notes here are original summaries; external archives you download have their own licenses (noted in `acquire/manifest.md`).
