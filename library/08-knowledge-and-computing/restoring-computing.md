# Restoring computing

Computers store and process the archive, run communications, control power systems, and eventually rebuild industry. Bringing even modest computing back multiplies every other capability. The strategy: **protect a seed of working hardware, then bootstrap upward.**

## Protect a seed first (do this now)
- Keep a **cold, shielded cache** of low-power computing that can read the archive after an electromagnetic event (see `checklists/shielded-storage.md`):
  - A low-power **laptop or single-board computer** (e.g. an ARM board) — they sip power and run off solar.
  - **The media readers** (USB, optical/M-DISC drive, tape drive) needed to access your archives.
  - **Spare storage** with the full library + ZIM archives.
  - **Microcontrollers** (for control/automation), cables, and a multimeter.
- Store it **unpowered, disconnected, shielded, and dry**, with printed startup instructions.

## Powering it
- These devices need very little power — a small solar + battery setup runs them (see `05-energy-and-power/`).
- Prefer efficient hardware; run only when needed; keep spares of the parts that fail (storage, batteries, power supplies).

## Reading the archive
- **Kiwix** reads offline `.zim` files (Wikipedia, Wikibooks, medical/engineering references) with no internet — the workhorse for offline knowledge (see `acquire/manifest.md`).
- The static site from `tools/build_index.py` opens in any browser with no server.
- Keep **operating system install media and drivers offline** so you can rebuild a machine — a computer you can't reinstall is one failure from useless.

## Repair and salvage
- Learn board-level basics: power supplies, connectors, storage swaps, reseating, and diagnosing with a multimeter (see `05-energy-and-power/electricity-basics.md`).
- Post-collapse, **working computers are salvage-rich** — RAM, storage, displays, power supplies, and boards can be swapped and combined.
- Keep printed hardware references and, ideally, schematics for your key devices.

## The software bootstrap
- Preserve a **self-hosting toolchain**: an OS, a compiler/interpreter, and source code that can rebuild itself. Open-source systems can be reconstructed from stored source given a working compiler.
- Store **offline copies of source repositories, documentation, and package archives** — you can't `apt install` or `git clone` from a dead internet.
- Preserve knowledge from the ground up: binary/logic, how CPUs work, assembly, a simple high-level language. With that chain, computing can be rebuilt even from simpler machines.
- Simpler, well-documented computers (retro/8-bit, single-board) are easier to understand, repair, and even reproduce — valuable teaching and fallback platforms.

## Networking without the internet
- Local **mesh networks** (see `06-communications/radio.md`) can reconnect machines and share the archive across a community.
- A single machine running Kiwix can serve the whole library to others over a local network.

## The long climb
1. Read the archive on protected hardware.
2. Restore local power and repair/salvage more machines.
3. Rebuild local servers and share knowledge over local networks.
4. Recover software from stored source using a working toolchain.
5. Rebuild the ability to *manufacture* electronics (very long-term; see `07-tools-and-manufacturing/`).

*Pair with:* `preserving-the-archive.md`, `checklists/shielded-storage.md`, `06-communications/radio.md`, and printed computing references (from digital logic up through operating systems and programming).
