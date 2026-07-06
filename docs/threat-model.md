# Threat model: what we are preserving against

The goal is not to predict one disaster but to design storage that survives a *class* of them. We plan for loss of: grid power, long-distance communications, industrial manufacturing, and global supply chains — for months to years.

## Scenarios considered

| Scenario | Primary loss | Notes |
|----------|-------------|-------|
| Severe geomagnetic storm (Carrington-class) | Long-distance power grid, some electronics | Historically real; the 1859 Carrington Event induced currents that damaged telegraph lines. A modern recurrence could damage high-voltage transformers that take months to replace. |
| Wide-area / cascading grid failure | Electricity, water pumping, refrigeration | Can be triggered by storms, cyber events, or equipment failure. |
| Pandemic / mass workforce loss | Supply chains, specialized labor | Knowledge held only in experts' heads is lost first. |
| Regional natural disaster (flood, quake, fire) | Local infrastructure and any single-site archive | Argues for geographic distribution. |
| Slow societal disruption | Institutional continuity, education | Knowledge decays if not actively maintained and taught. |

## Failure modes of the *archive itself*

Designing storage means assuming each medium fails:

- **Digital bit-rot & media failure.** SSDs lose charge when unpowered for years; HDDs seize; flash wears out. Mitigation: multiple media types, periodic refresh (`docs/maintenance.md`), checksums (`acquire/verify.sh`).
- **Format obsolescence.** Proprietary formats become unreadable. Mitigation: plain text, Markdown, PDF/A, open ZIM.
- **Single-site loss.** Fire/flood/theft destroys everything in one place. Mitigation: geographically distributed caches (`checklists/distributed-caches.md`).
- **Electromagnetic damage to electronics.** Mitigation: keep a *cold* copy of key electronics in shielded storage (`checklists/shielded-storage.md`).
- **Loss of the reader.** No power, no device. Mitigation: printed copies (`checklists/printed-library.md`) and human-readable formats.

## Defense strategy: redundancy in four dimensions

1. **Medium** — the same knowledge on SSD, HDD, M-DISC optical, tape, and paper.
2. **Location** — at least three geographically separated caches.
3. **Form** — digital, printed, and human (people trained to use and teach it).
4. **Time** — scheduled verification and refresh so copies don't silently rot.

No copy is trusted alone. The library is considered "safe" only when losing any single medium, site, or format still leaves a complete collection.
