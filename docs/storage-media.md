# Storage media guide

No single medium is durable enough. Combine them so their failure modes don't overlap.

## Comparison

| Medium | Practical lifespan (unpowered, stored well) | Capacity | Strengths | Weaknesses |
|--------|---------------------------------------------|----------|-----------|------------|
| **Paper (acid-free)** | Centuries | Very low | No device needed; human-readable; EMP-proof | Bulky; flammable; limited data |
| **M-DISC (archival optical)** | Vendor and planning claims vary; do not treat as a guarantee | ~4.7–100 GB/disc | Write-once optical layer; passive when stored | Needs a compatible drive; slow; reader obsolescence |
| **Standard optical (BD-R/DVD)** | ~5–30 yrs, variable | ~25–100 GB | Cheap; read-only, immune to accidental writes | Dye degrades; quality varies |
| **HDD (spinning disk)** | Conservative cold-storage planning horizon is short and model-dependent | Multi-TB | Cheap per TB; huge capacity | Mechanical failure; sensitive to shock; reader and interface dependence |
| **SSD / flash** | Charge retention is temperature, wear, and controller dependent; plan frequent refresh | Multi-TB | Fast; shock-resistant; compact | **Not for cold storage** — refresh regularly |
| **LTO magnetic tape** | ~15–30 yrs | Multi-TB/cartridge | Excellent archival density and longevity | Needs a tape drive; sequential access |
| **Human memory / skill** | One lifetime | — | Survives all hardware loss | Must be actively taught forward |

## Rules of thumb

- **Never rely on flash/SSD for long-term cold storage.** Use it for working copies; keep archival copies on optical, tape, film, paper, ceramic, or metal.
- **Keep at least three copies on at least two different media types**, in at least two locations (the "3-2-1" rule, extended for distribution).
- **Store cool, dry, and dark.** Heat and humidity are the enemies of every medium. Silica gel + sealed containers.
- **Label human-readably.** Each cache should include a printed index and instructions (`checklists/`) so a finder knows what it is and how to read it.
- **Store the readers, too.** A tape, film, or optical disc is useless without a compatible read path. Keep documented readers, spare cables, power supplies, and format specifications with the archive (`checklists/shielded-storage.md`).

## Recommended layout per cache

Each distributed cache should contain:

1. **Working digital copy** — HDD or SSD with the full library + downloaded ZIM archives.
2. **Archival digital copy** — M-DISC set and/or LTO tape of the same data + checksums.
3. **Printed core** — the priority books and this library's key notes on paper.
4. **A reader kit** — a low-power device (see `checklists/shielded-storage.md`) capable of reading the media, stored shielded.
5. **A printed index + instructions** so the cache is self-explaining.
