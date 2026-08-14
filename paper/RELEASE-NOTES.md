# Apocalyptics research release 1.0.0

This release packages the preservation architecture, language bridge, cache design, provenance rules, technical recovery curriculum, manufacturing safety boundaries, acquisition controls, and the accompanying research paper.

## Included

- `apocalyptics-recovery-archive.md`: citable research paper in plain Markdown.
- `references.bib`: starter bibliography for preservation and recovery references.
- The repository's `docs/` preservation specifications and `library/` recovery chapters.
- Acquisition manifests that distinguish catalog pointers from pinned, hash-verified direct downloads.

## Scope and status

This is a design and documentation release. It is not a certification, a complete library of human knowledge, or a guarantee of survival. Experimental storage technologies are explicitly non-core. Amber technical topics require local professional review and safe test conditions.

## Reproducibility

Build the offline site with `python3 tools/build_index.py`. Validate the acquisition scripts with `bash -n acquire/download.sh`, `bash -n acquire/verify.sh`, and `bash acquire/download.sh --dry-run`. Build the PDF from the Markdown paper using `python3 paper/build_paper.py --input paper/apocalyptics-recovery-archive.md --output ../outputs/apocalyptics-recovery-archive.pdf` from the repository directory, after installing the dependencies listed in `paper/requirements.txt`.
