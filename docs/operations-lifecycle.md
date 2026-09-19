# Operations lifecycle and readiness

Apocalyptics is useful only when people can prepare, operate, recover, and
learn from the archive under stress. This lifecycle turns a static collection
into a small, auditable continuity program.

## Lifecycle

1. **Prepare** — confirm custodians, media, power, readers, source licenses,
   and the current release manifest.
2. **Observe** — record cache condition, available capability, environmental
   limits, and evidence without guessing at causes.
3. **Decide** — name an incident lead, define the objective, select the safest
   viable cache, and document uncertainty.
4. **Isolate** — stop using suspected media, devices, or network paths; preserve
   evidence and keep one known-good copy untouched.
5. **Stabilize** — restore the minimum safe reader path, people rotation, power,
   water, communication, and access control needed for recovery.
6. **Recover** — restore from an independent cache, verify hashes, rebuild the
   offline site, and record the exact revision used.
7. **Verify** — run the validation suite, inspect representative pages, and
   perform a human comprehension check.
8. **Reconnect** — only after local evidence is preserved, reconnect to fetch
   updates or compare sources; never overwrite the last known-good copy.
9. **Learn** — create a corrective action, assign an owner, set a review date,
   and update the next drill.

## Readiness levels

| Level | Capability | Evidence |
|---|---|---|
| R0 | Inventory known | Custodian, cache location class, and media list recorded |
| R1 | Reader path works | Protected reader boots and opens the printed/digital core |
| R2 | Integrity verified | Checksums and representative page checks pass |
| R3 | Recovery practiced | A file is restored from an independent cache |
| R4 | People can operate | Two people complete the drill and explain uncertainty |
| R5 | Local continuity | Power, communication, governance, and succession are documented |
| R6 | Reconnection controlled | Updates are reviewed, pinned, licensed, hashed, and reversible |

## Time and continuity targets

Each cache should state, in plain language:

- **RTO:** how quickly the minimum reader path should be restored;
- **RPO:** how much archive change may be lost after the last verified copy;
- **MTPD:** the longest tolerable period before loss of the capability causes
  unacceptable harm.

Targets are planning assumptions, not guarantees. A drill record must include
the observed time, failed steps, environmental conditions, and corrective action.
The machine-readable template lives in `drills/example-record.json`.

## Competency and succession

For every critical capability, name a primary, a backup, the evidence of
competence, and the next teaching action. Do not make one person the only holder
of the recovery key, reader knowledge, or source provenance.
