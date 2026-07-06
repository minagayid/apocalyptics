# Electricity basics and safety

Electricity powers water pumping, refrigeration (food and medicine), lighting, communications, and tools. Even a little restored power multiplies capability. This note covers the fundamentals and — critically — **safety**, since electricity kills the careless.

## The core concepts
- **Voltage (V)** — electrical "pressure" that pushes current. Measured in volts.
- **Current (I)** — the flow of charge. Measured in amps.
- **Resistance (R)** — opposition to flow. Measured in ohms.
- **Ohm's law:** **V = I × R.** The relationship behind almost all basic circuit reasoning.
- **Power (P)** — rate of energy use. **P = V × I** (watts). Energy over time is watt-hours (Wh) — what batteries store and appliances consume.

## AC vs DC
- **DC (direct current)** — from batteries and solar panels; flows one direction. Simple, safe at low voltage, ideal for local off-grid systems.
- **AC (alternating current)** — from grid and generators; reverses periodically; easy to transform to different voltages, so it travels efficiently. Most household appliances use AC.
- An **inverter** converts battery DC → household AC; a **rectifier/charger** converts AC → DC to charge batteries.

## A minimal off-grid system
1. **Source** — solar panels, small wind, generator, or manual/bicycle generator (see `renewables-and-storage.md`).
2. **Charge controller** — regulates charging so batteries aren't damaged (essential for solar).
3. **Battery bank** — stores energy for when the source isn't producing.
4. **Inverter** — supplies AC loads (skip it and run DC loads directly to save energy).
5. **Loads** — lights (LED — very efficient), radio, charging, pumps, refrigeration.

Size the system to your real needs: add up watt-hours per day, then provide enough generation and storage with margin.

## Safety — read before touching anything
- **Voltage that can kill:** even household AC (120/230 V) can be lethal. High-voltage lines and large battery banks are extremely dangerous.
- **Assume every conductor is live** until you've proven it dead. Use a tester.
- **Never work on live circuits.** Disconnect the source; verify; then work.
- **Batteries:** lead-acid gives off explosive hydrogen (ventilate, no flames/sparks) and holds acid (eye/skin hazard). Lithium batteries can catch fire if abused (over-charge, short, puncture, overheat) — use correct chargers and protection circuits.
- **Fuses and breakers** protect against fire from shorts/overloads — always include correctly rated protection.
- **Grounding** protects people and equipment — understand and use it.
- **Generators produce carbon monoxide** — run them outdoors, never enclosed.
- **Back-feeding** a generator into house wiring without a proper transfer switch can electrocute others and damage equipment.

## Measuring and diagnosing
- A **multimeter** (voltage, current, resistance, continuity) is the single most useful electrical tool — keep one (shielded — see `checklists/shielded-storage.md`) and learn to use it.
- Learn to read simple schematics and trace circuits.

*Pair with:* `renewables-and-storage.md`, `07-tools-and-manufacturing/`, and printed electronics/electrical references (e.g. *The Art of Electronics*, an electrician's handbook, ARRL references).
