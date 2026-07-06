# Maintenance schedule

An archive that isn't maintained silently rots. This is the minimum routine to keep the library alive and trustworthy.

## Why maintenance matters

- Flash/SSD loses charge; refresh restores it.
- HDDs benefit from being powered and read occasionally.
- Checksums catch bit-rot before it spreads to every copy.
- Content goes stale; references and manifests need updating.

## Schedule

| Interval | Action |
|----------|--------|
| **Every 6 months** | Power on each digital cache. Run `acquire/verify.sh` to checksum all files. Copy any file that fails verification from a good copy. |
| **Every 12 months** | Rewrite SSD/flash archives (copy off and back on) to refresh cell charge. Test-read a random sample of optical/tape media. |
| **Every 2–3 years** | Re-download refreshed external archives (new Wikipedia/Gutenberg snapshots) per `acquire/manifest.md`. Migrate to current media if a format is aging out. |
| **Ongoing** | When you add or correct a note in `library/`, rebuild the site (`tools/build_index.py`) and re-cut the affected caches. |

## Verification workflow

```bash
# Generate/refresh checksums after any change to acquired archives
cd acquire && sha256sum -c checksums.sha256   # verify existing
# (download.sh writes checksums.sha256 as it fetches)
```

For the curated `library/` notes, keep them in git so history and integrity are tracked automatically.

## Distribution discipline

- After each 6-month verification, confirm all caches are still **in place and complete** (see `checklists/distributed-caches.md`).
- If any cache is compromised, rebuild it from the others before doing anything else — never let the copy count drop to one.

## Human maintenance

The most fragile part of the archive is the knowledge of *how to use it*. At least a few people should:

- Know where every cache is.
- Know how to build the offline site and mount the ZIM archives.
- Be able to read and apply the priority printed references.

Teach it forward. A library with no readers is already lost.
