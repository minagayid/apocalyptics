# Preserving the archive

This library is itself something to be preserved. This note is the meta-layer: how to keep *knowledge* alive across time, hardware failure, and format obsolescence.

## The three enemies of preserved knowledge
1. **Media decay** — every storage medium fails eventually (see `docs/storage-media.md`).
2. **Format obsolescence** — data survives but nothing can read the format.
3. **Loss of readers** — the people or machines that could use it are gone.

The defenses are redundancy, open formats, and human continuity.

## Redundancy (see `docs/threat-model.md`)
Store the same knowledge across:
- **Multiple media** (paper, optical/M-DISC, tape, HDD, SSD) so no single failure mode wipes it.
- **Multiple locations** (`checklists/distributed-caches.md`) so no single disaster wipes it.
- **Multiple forms** (digital, printed, human memory) so no single technology level wipes it.

## Open, durable formats
- Prefer **plain text, Markdown, PDF/A, open ZIM, plain image formats** over proprietary ones.
- Simple formats can be recovered even by reverse-engineering; proprietary/encrypted ones may be lost forever.
- Store the **format specifications themselves** alongside the data, in plain text, so a future reader can decode it.
- Avoid encrypting archival copies of knowledge you want to survive — a lost key = lost knowledge.

## Integrity verification
- Keep **checksums** (`acquire/verify.sh`, `sha256`) so silent bit-rot is caught and repaired from good copies before it spreads.
- Verify on a schedule (`docs/maintenance.md`); never let the good-copy count reach one.

## Curate for value density
You can't save everything on paper, so prioritize by **how much capability each item restores**:
1. How to keep people alive (this library's stages 1–4).
2. How to make more knowledge readable (this note; how to power and read the archive).
3. How to rebuild the tools that rebuild everything (stages 5–9).
Foundational, timeless references outrank ephemeral detail.

## Human continuity — the deepest layer
- Hardware and paper are inert without readers. **Teach people** to use, maintain, and teach the archive (see `09-rebuilding-society/education.md`).
- Oral tradition and apprenticeship carried knowledge for most of history; keep that channel alive alongside the written one.
- Document *where everything is* and *how to read it* in human-readable form in every cache — a self-explaining archive.

## The bootstrap chain
Design the archive so it explains, in order:
1. **Read the paper** (needs only literacy).
2. From paper, **restore basic power and a reader** (stages 5, and below).
3. With a reader, **access the digital archive** (ZIM, files).
4. With the digital archive, **rebuild computing and beyond** (`restoring-computing.md`).
Each step must be reachable using only the steps before it.

*Pair with:* `restoring-computing.md`, `docs/storage-media.md`, `docs/maintenance.md`, `checklists/`.
