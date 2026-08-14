# Apocalyptics Recovery Expansion Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Expand Apocalyptics into a technically grounded, language-resilient, non-weaponized archive for preserving knowledge and rebuilding essential capability after large-scale disruption.

**Architecture:** Add a preservation standard, a language bridge, a capability-dependency map, technical and manufacturing chapters, and stronger acquisition metadata. Assemble the same source material into a citable research paper and a reproducible PDF release. The archive remains offline-first and graceful-degradation oriented.

**Tech Stack:** Markdown, Python standard library, shell scripts, Git, reportlab, pypdf/pdfplumber, Poppler, GitHub, Zenodo, ORCID.

## Global Constraints

- No instructions for weapons, explosives, toxic synthesis, sabotage, or causing harm.
- Prefer open, self-describing formats and legally redistributable sources.
- Distinguish established guidance, project synthesis, experimental media, and unvalidated claims.
- Preserve current repository structure and avoid unrelated refactors.
- Do not publish externally until artifacts pass local validation and the user-authorized browser upload step.

---

### Task 1: Preservation and language specifications

**Files:**
- Create: `docs/preservation-standard.md`
- Create: `docs/media-risk-register.md`
- Create: `docs/language-bridge.md`
- Create: `docs/cache-specification.md`
- Create: `docs/capability-dependency-map.md`
- Create: `docs/authenticity-and-manifests.md`
- Create: `docs/testing-and-validation.md`

- [ ] Write the common document template: objective, prerequisites, materials, tools, steps, verification, failure modes, substitutes, safety, sources, and confidence.
- [ ] Define the layered archive: witness, language bridge, printed core, analog copy, digital bundle, reader/power seed, living teaching layer, and distributed custodians.
- [ ] Define the media and threat matrix without promising exact lifetimes.
- [ ] Define a language-decoding ladder using objects, pictograms, numbers, geometry, measurements, lexicons, grammar, and worked examples.
- [ ] Define cache contents, independent-copy rules, custody, maintenance, and recovery drills.
- [ ] Define authenticity metadata, hashes, signatures where available, licenses, versions, provenance, and repair records.
- [ ] Define validation experiments: offline build, reader recovery, checksum repair, language-bridge comprehension, and cache inspection.

### Task 2: Technical and manufacturing expansion

**Files:**
- Create: `library/05-energy-and-power/energy-bootstrap.md`
- Create: `library/06-communications/communications-bootstrap.md`
- Create: `library/07-tools-and-manufacturing/manufacturing-bootstrap.md`
- Create: `library/07-tools-and-manufacturing/materials-selection.md`
- Create: `library/07-tools-and-manufacturing/metrology-and-quality.md`
- Create: `library/07-tools-and-manufacturing/workshop-safety.md`
- Create: `library/08-knowledge-and-computing/software-bootstrap.md`
- Create: `library/08-knowledge-and-computing/data-formats-and-decoders.md`
- Create: `library/09-rebuilding-society/technical-education.md`

- [ ] Add safe recovery paths for power, communications, workshop capability, materials, measurement, software, and teaching.
- [ ] Organize each chapter by salvage, hand-tool, small-workshop, and industrial stages.
- [ ] Include verification and failure modes, not just procedural steps.
- [ ] Keep specialized chemical, medical, and electrical content bounded by safety warnings and expert-review notes.
- [ ] Add a capability dependency map so readers know what must be restored first.

### Task 3: Acquisition and reproducibility improvements

**Files:**
- Modify: `acquire/sources.tsv`
- Modify: `acquire/download.sh`
- Modify: `acquire/verify.sh`
- Modify: `docs/maintenance.md`
- Modify: `docs/storage-media.md`

- [ ] Extend source metadata with exact file URLs, version/date, license, expected size, hash, and notes.
- [ ] Download into temporary files and promote only after successful completion.
- [ ] Detect missing files and distinguish integrity verification from authenticity verification.
- [ ] Add recovery/parity guidance without making external archives mandatory.
- [ ] Replace optimistic media-life language with conservative planning horizons and reader-availability requirements.

### Task 4: Research paper and release artifact

**Files:**
- Create: `paper/apocalyptics-recovery-archive.md`
- Create: `paper/references.bib`
- Create: `paper/RELEASE-NOTES.md`
- Create: `paper/build_paper.py`
- Create: `paper/requirements.txt`

- [ ] Write the paper with abstract, introduction, threat model, architecture, language bridge, technical bootstrap, validation protocol, limitations, ethics, and conclusion.
- [ ] Cite repository artifacts and external authoritative sources.
- [ ] State clearly which parts are project design, which are evidence-backed, and which require future testing.
- [ ] Generate a polished PDF and extract text for a structural check.
- [ ] Render all PDF pages to PNG and inspect for clipping, unreadable tables, broken citations, or missing glyphs.

### Task 5: Verification and publication preparation

- [ ] Run the offline site builder and verify links and page count.
- [ ] Run shell syntax checks and dry-run acquisition checks where supported.
- [ ] Run paper build, PDF metadata checks, extraction, and render inspection.
- [ ] Commit the repository changes on the feature branch.
- [ ] Push the branch and open a draft PR for review.
- [ ] Use Chrome to upload the final PDF to Zenodo, record the DOI/record URL, and add the publication to ORCID if the account is authenticated.
- [ ] Reopen and verify the Zenodo record and ORCID work entry.

