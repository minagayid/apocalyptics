# AI and robotics continuity threat model

Autonomous or semi-autonomous tools can become unavailable, misleading, or
unsafe during a disruption. This document is a defensive continuity reference:
it describes recognition, isolation, evidence preservation, and safe handoff.
It does not provide instructions for weaponization, bypassing safeguards, or
interfering with systems that are not under local authority.

## Failure classes

| Class | Warning signs | Safe first response |
|---|---|---|
| Loss of dependency | Model, package, map, or service cannot be retrieved | Switch to the last verified offline artifact and record the missing dependency |
| Bad provenance | Unknown model revision, altered prompt, or missing checksum | Isolate the artifact from operational use; compare with a known-good manifest |
| Sensor degradation | Clock drift, stale readings, occlusion, or contradictory sensors | Stop autonomous decisions; label observations as uncertain and use human review |
| Unsafe actuation | Unexpected motion, heat, pressure, energy use, or access change | Use the vendor/local emergency stop and physically clear the hazard zone |
| Data exposure | Sensitive location, identity, or operational data leaves the approved boundary | Disconnect the affected path, preserve logs, and notify the responsible custodian |

## Incident and quarantine sequence

1. **Declare:** record time, operator, system identity, observed symptom, and
   immediate hazards.
2. **Protect people:** use established emergency-stop and lockout procedures;
   do not experiment on an energized or moving system.
3. **Isolate:** remove the system from decision and actuation paths, preserve the
   last known-good configuration, and prevent automatic restart.
4. **Preserve:** copy logs, model identifiers, manifests, and sensor snapshots
   to write-protected or independently hashed storage.
5. **Assess:** compare observations with the threat model and identify whether
   the failure is data, model, dependency, sensor, actuator, or governance.
6. **Recover conservatively:** restore only from a verified artifact, run a
   no-actuation check, and require a qualified human to approve reconnection.
7. **Learn:** record the corrective action, evidence, owner, review date, and
   whether the readiness level changed.

## Readiness boundary

An AI or robotic system is not considered operational merely because it boots or
produces plausible output. The archive should preserve the model card, data
scope, dependency list, known limitations, emergency-stop path, human override,
and a repeatable test that demonstrates the intended bounded behavior.
