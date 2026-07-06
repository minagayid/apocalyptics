# Renewable and stored power

Fuel supplies end; sun, wind, water, and muscle don't. A resilient system uses **diverse sources** so no single failure leaves you dark.

## Solar photovoltaic (PV)
The most practical off-grid source for most people.
- Panels produce **DC** in sunlight; a **charge controller** (MPPT is more efficient than PWM) feeds a battery bank; an **inverter** supplies AC if needed.
- Durable (often 20–25+ years), silent, no moving parts, no fuel.
- Output drops with clouds, shade, dirt, and angle — keep panels clean and aimed.
- **Store spare panels, controllers, and inverters shielded** (see `checklists/shielded-storage.md`); these are the parts you can't easily make.

## Wind
- Small turbines suit windy sites; complement solar (often windy when cloudy).
- More moving parts and maintenance than solar; site them high and clear of turbulence.
- A basic turbine can be built/repaired with printed plans and salvaged motors/alternators.

## Micro-hydro
- If you have flowing water with a drop, a small hydro turbine can give steady **24/7** power — often the best off-grid source where available.
- Needs consistent flow and head; screen intakes; protect against flooding.

## Human and mechanical power
- **Bicycle/hand generators** — modest power for charging radios, lights, tools; always available.
- Direct mechanical use (treadle, water wheel, windmill) for pumping, grinding, and driving machines can skip electricity entirely — sometimes the simplest answer.

## Combustion generators (bridge, not foundation)
- Fuel generators are useful *while fuel lasts* — treat as backup, not primary.
- Run **outdoors only** (carbon monoxide); maintain; store fuel safely; stabilize stored fuel (it degrades over months).
- Wood gas, biogas (from waste digestion), and ethanol are locally producible fuels worth preserving knowledge of.

## Energy storage
- **Batteries:**
  - *Lead-acid* — cheap, robust, recyclable, tolerant; heavy; needs ventilation and maintenance; don't deep-discharge repeatedly.
  - *Lithium (LiFePO₄)* — light, long cycle life, efficient; needs a proper BMS and correct charging; fire risk if abused.
  - Keep spares; batteries wear out and are hard to manufacture — extend life by not over-discharging, keeping cool, and charging correctly.
- **Non-battery storage:** pumped water (pump uphill when you have surplus, run it down through a turbine later), flywheels, and thermal mass (store heat/cold) all sidestep battery limits.

## Efficiency first — the cheapest watt is the one you don't use
- **LED lighting**, efficient appliances, insulation, and doing energy-hungry tasks when the sun/wind is producing all stretch a small system enormously.
- Run DC loads directly off the battery where possible to avoid inverter losses.
- Prioritize loads: refrigeration for medicine/food, water pumping, communications, light.

## Resilience design
- **Diversify sources** (solar + wind + human + fuel bridge).
- **Keep spares** of the irreplaceable electronics, shielded.
- **Modularity** — many small systems fail more gracefully than one big one.
- Keep printed wiring diagrams and repair references with each system.

*Pair with:* `electricity-basics.md`, `checklists/shielded-storage.md`, and printed off-grid/renewable-energy manuals.
