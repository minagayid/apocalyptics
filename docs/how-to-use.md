# How to use this library

This library is layered so it stays useful no matter how much technology survives.

## If you have a working computer

1. Read the curated notes directly: every file in `library/` is plain Markdown and opens in any text editor.
2. Build the browsable site: `python3 tools/build_index.py`, then open `site/index.html` in a browser. No internet or server required.
3. Mount your large archives. If you downloaded the Kiwix `.zim` files listed in `acquire/manifest.md`, run `kiwix-serve` (or the `kiwix-desktop` app) to read a full offline copy of Wikipedia, Wikibooks, medical references, etc.

## If you have only a phone/tablet

- The `.zim` archives can be read with the **Kiwix** app (Android/iOS), fully offline.
- Copy the `site/` folder onto the device; most browsers open local HTML.

## If you have only printed material

- `checklists/printed-library.md` lists the priority books to have on paper.
- The `library/` notes are written to be printed as-is: short sections, no color dependence, no external links required to understand them.

## If you have only this repository as text

Start with `library/00-index.md`. It is an ordered reading path from "keep people alive this week" to "rebuild an industrial base." Each numbered directory is a stage.

## Recommended reading order

| Stage | Directory | Purpose |
|-------|-----------|---------|
| 1 | `01-immediate-survival` | Water, warmth, first aid, security in the first days |
| 2 | `02-water-and-sanitation` | Clean water and waste handling for the long term |
| 3 | `03-food-and-agriculture` | Growing, storing, and preserving food |
| 4 | `04-health-and-medicine` | Ongoing medical care and disease prevention |
| 5 | `05-energy-and-power` | Restoring electricity and fuel |
| 6 | `06-communications` | Radio, messaging, and coordination |
| 7 | `07-tools-and-manufacturing` | Making and repairing tools and parts |
| 8 | `08-knowledge-and-computing` | Preserving and restoring information systems |
| 9 | `09-rebuilding-society` | Governance, education, industry, science |

## Keeping it alive

A library only survives if it is maintained. See `docs/maintenance.md` for the verification and refresh schedule.
