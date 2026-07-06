# Distributed caches checklist

A single archive in one place is one fire, flood, or theft away from total loss. **Geographic distribution** is the defense: multiple complete, independent caches far enough apart that no single event destroys more than one.

## The rule
- [ ] At least **three** complete caches.
- [ ] **Geographically separated** — different buildings at minimum; ideally different areas/regions, on different flood plains, power grids, and hazard zones.
- [ ] **Each cache is independently complete** — losing any one leaves the collection whole.
- [ ] **No cache is the only copy of anything.**

## What a complete cache contains
Each cache should be a self-sufficient library-in-a-box (see `docs/storage-media.md`):
- [ ] **Working digital copy** — HDD/SSD with the full `library/` + downloaded ZIM archives + the built `site/`
- [ ] **Archival digital copy** — M-DISC set and/or LTO tape of the same data, plus `checksums.sha256`
- [ ] **Printed core** — the Priority 1–2 books from `printed-library.md`, plus printed key notes
- [ ] **Shielded reader kit** — a low-power device + media readers that can access the archive (`shielded-storage.md`)
- [ ] **Renewable power** to run the reader — small solar panel + battery (`library/05-energy-and-power/`)
- [ ] **A printed cache index + instructions** — what's here, how to read it, where the *other* caches are (so a finder can reconstruct the network)
- [ ] **A seed bank duplicate** if you keep one (`library/03-food-and-agriculture/seed-saving.md`)

## Siting a cache
- **Cool, dry, dark, stable** temperature and humidity — the enemies of every medium.
- **Above flood level**, away from fire load, protected from pests and water ingress.
- **Physically secure** but **findable by the right people** — record locations in each *other* cache's index.
- Consider **trusted partners** in different locations holding caches for mutual resilience.

## Record-keeping (do this and keep it current)
Maintain a **master cache register** (kept, in turn, in every cache and with trusted people):
- [ ] Cache ID / location / who maintains it
- [ ] Contents inventory and media types
- [ ] Last verified date (`verify.sh`, `docs/maintenance.md`)
- [ ] Access/recovery instructions

## Verification & discipline
- On the 6-month cycle (`docs/maintenance.md`): confirm each cache is **present, intact, and complete**, and run integrity checks.
- If any cache is lost or fails, **rebuild it from the others before doing anything else** — never let the number of good copies drop toward one.
- After adding/correcting content, **re-cut and redistribute** the affected caches so they don't drift out of sync.

## Reality check
Distribution is the single most effective protection against catastrophic loss — more than any one durable medium. A modest collection copied to three well-chosen places beats a perfect archive in one.

*Pair with:* `docs/threat-model.md`, `docs/storage-media.md`, `docs/maintenance.md`, `shielded-storage.md`, `printed-library.md`.
