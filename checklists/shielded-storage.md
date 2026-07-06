# Shielded storage checklist

A severe geomagnetic storm or electromagnetic event can damage unprotected electronics. The defense is simple and well understood: keep a **cold spare** of your most important electronics inside a **Faraday enclosure** — a continuous conductive shell that keeps electromagnetic energy out. This protects *preservation and recovery* equipment; it's basic, defensive engineering.

## The principle (Faraday shielding)
A continuous conductive enclosure surrounds its contents with a conductive shell, so external electromagnetic fields are largely excluded from the interior. To work as protection storage it needs:

- [ ] **A continuous conductive enclosure** — metal on all sides with no significant gaps (a fully closed metal box, can, or foil-wrapped container).
- [ ] **Good conductive contact at seams/lids** — the lid must make solid metal-to-metal contact all the way around (conductive gaskets or tape help). A gap is a leak.
- [ ] **Insulated contents** — the electronics inside must **not** touch the conductive shell directly. Line the interior with a non-conductive layer (cardboard, foam, plastic, cloth) so nothing bridges to the metal.
- [ ] **Contents fully enclosed** — no wires, antennas, or cables poking out.

Common approaches: a sealed metal trash can with a tight lid (contents boxed/insulated inside), a metal ammo can (note: painted seams can reduce contact — ensure conductive closure), or items wrapped in several layers of heavy-duty foil over an insulating inner wrapper. Nested layers (insulated item → foil → metal box) add margin.

## What to store shielded (cold spares)
Keep these **unpowered, disconnected, dry, and boxed** inside the enclosure — a recovery seed:
- [ ] A low-power **laptop or single-board computer** able to read the archive
- [ ] **External drives / storage** holding the full library + ZIM archives (a backup copy)
- [ ] **Media readers** you'll need (USB, optical/M-DISC, tape drive)
- [ ] **Radios** — shortwave receiver + two-way/ham handheld (see `library/06-communications/`)
- [ ] **Solar charge controller(s) and a small inverter** (spares — the parts you can't make)
- [ ] **Microcontrollers**, a **multimeter**, and basic diagnostic instruments
- [ ] **Satellite communicator / GPS** if you keep one
- [ ] Spare **power supplies, cables, and batteries** (store batteries per their safety needs)

## Do / don't
- **Do** keep contents insulated from the metal shell.
- **Do** keep a **printed instruction card** inside each enclosure: what's here, how to start it, where the archives are.
- **Do** keep at least one shielded kit in **each distributed cache** (`distributed-caches.md`).
- **Do** include a **desiccant** (silica gel) to fight moisture; store cool and dry.
- **Don't** run cables in or out — that defeats the shield.
- **Don't** rely on a shielded copy as your *only* copy — it's one layer of the redundancy plan, not a replacement for distribution and printing.
- **Don't** power the cold spares routinely — keep them off-grid and disconnected until needed.

## Maintenance
- On the 12-month cycle (`docs/maintenance.md`), briefly power up the cold electronics to confirm they still work and to refresh any storage, then return them to shielded, unpowered storage.
- Verify the enclosure is still intact and sealing well.

## Reality check
Not every device can or should be hardened — the strategy is **graceful degradation**: protect a small, well-chosen seed that can bootstrap the rest, back it up with printed knowledge and distribution, and accept that some equipment may be lost. Redundancy, not invulnerability.

*Pair with:* `docs/threat-model.md`, `library/05-energy-and-power/`, `library/08-knowledge-and-computing/restoring-computing.md`.
