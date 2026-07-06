# Acquisition manifest — the large offline archives

The curated notes in `library/` are the *index and orientation*. The bulk of humanity's recorded knowledge lives in large external corpora you copy onto durable media. This manifest lists high-value, **freely and legally downloadable** archives, roughly in priority order.

> **Storage note:** a fairly complete offline knowledge collection is on the order of **1–3 TB**. A curated core fits on a few hundred GB; a single 256 GB drive holds a life-saving subset. Plan media accordingly (see `docs/storage-media.md`).

> **Legality:** everything below is offered for free offline download by its publisher, or is public-domain / openly licensed. Respect each archive's license. Do not include anything you don't have the right to copy.

## Tier 0 — Reference core (highest priority, ~50–200 GB)

| Archive | What it is | Source / format | Approx size |
|---------|-----------|-----------------|-------------|
| **Wikipedia (with images)** | General encyclopedia | Kiwix `.zim` (`wikipedia_en_all_maxi`) | ~90 GB |
| **Wikipedia (no images / "mini")** | Same, tiny fallback | Kiwix `.zim` | ~10–50 GB |
| **Wikibooks** | Open textbooks | Kiwix `.zim` | ~a few GB |
| **Wiktionary** | Dictionary/definitions | Kiwix `.zim` | ~a few GB |
| **Wikiversity / Wikisource** | Learning materials, source texts | Kiwix `.zim` | varies |

## Tier 1 — Survival, medical, and practical (critical)

| Archive | What it is | Source / format |
|---------|-----------|-----------------|
| **Medical references** (e.g. WikiMed / medical `.zim`) | Offline medical encyclopedia | Kiwix `.zim` |
| **Where There Is No Doctor / No Dentist** | Community health without hospitals | Hesperian (free PDFs, openly available) |
| **Appropriate Technology Library / survival collections** | Practical how-to (water, energy, building, ag) | Kiwix `.zim` collections |
| **iFixit / repair guides** | Fixing devices and machines | Kiwix `.zim` |
| **Ready.gov / Red Cross preparedness** | Official disaster guidance | Public PDFs |

## Tier 2 — Books and literature (public domain)

| Archive | What it is | Source / format |
|---------|-----------|-----------------|
| **Project Gutenberg** | ~70k+ public-domain books | gutenberg.org (mirrors, bulk download); also Kiwix `.zim` |
| **Standard Ebooks** | Polished public-domain classics | standardebooks.org |
| **Internet Archive collections** | Vast scanned book/media library | archive.org (select and download openly licensed items) |

## Tier 3 — Technical, scientific, and educational

| Archive | What it is | Source / format |
|---------|-----------|-----------------|
| **OpenStax textbooks** | Free peer-reviewed college textbooks (physics, bio, chem, math, etc.) | openstax.org (PDFs) |
| **MIT OpenCourseWare** | University course materials | Kiwix `.zim` / ocw.mit.edu |
| **Khan Academy** | Lessons K-12 through early college | Kiwix `.zim` |
| **Wikispecies / biodiversity, PLOS / open-access papers** | Science literature | various open archives |
| **arXiv (selected)** | Preprint scientific papers | arxiv.org (bulk options) |

## Tier 4 — Maps, data, and code

| Archive | What it is | Source / format |
|---------|-----------|-----------------|
| **OpenStreetMap extracts** | Offline maps of your region/world | geofabrik.de extracts; offline map apps |
| **Software source & docs** | Toolchains, OSes, package archives, language docs | mirror the repos/distros you rely on |
| **Seed/agriculture databases, plant guides** | Growing references | open ag resources |

## How Kiwix / ZIM works
- **ZIM** is an open, compressed archive format for offline web content.
- **Kiwix** (desktop, mobile, `kiwix-serve`) reads `.zim` files with **no internet**.
- Browse and download curated `.zim` files from the official Kiwix library (see the current catalog at library.kiwix.org).
- One machine running `kiwix-serve` can share the whole collection over a local network (`06-communications/`, `08-knowledge-and-computing/`).

## Selecting for your situation
- **Tight on space?** Take: a Wikipedia mini `.zim`, one medical `.zim`, Where There Is No Doctor, an appropriate-technology collection, OpenStax core textbooks, and a Gutenberg subset. That core fits on a single large USB drive and covers the most life-critical knowledge.
- **Room to spare?** Add full Wikipedia with images, MIT OCW, Khan Academy, full Gutenberg, regional maps, and source-code mirrors.

## Next steps
1. Edit `download.sh` to point at the current URLs you've chosen (URLs change; the script ships with placeholders and a dry-run mode).
2. Run `bash download.sh --dry-run` to preview, then `bash download.sh` to fetch.
3. Run `bash verify.sh` to checksum everything for long-term integrity.
4. Copy to durable media per `docs/storage-media.md` and distribute per `checklists/distributed-caches.md`.
