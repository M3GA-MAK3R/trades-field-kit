# DM Sheet — The Charge Is Leaking

Fiction only; see the [module README](README.md) and [safety boundaries](../../docs/SAFETY.md).
Rules are in [mechanics](mechanics.md).

## The World in Numbers

These are worked from real orbital and climate physics, simplified for play.

| Body | Facts for the table |
|---|---|
| **The Maw** (black hole) | About 4 million solar masses, dimly glowing. A bright point in the sky that never moves. |
| **The blanet** | 1,000 Earth masses (about 3 Jupiters), 1 parsec from the Maw. Its orbit takes about 47,000 years at about 131 km/s, so there are no seasons. |
| **The cozy moon** | Half Earth's mass, 0.78 g, tidally locked. The day is 22.1 hours. |
| **Sky (Glowside)** | An ember-red blanet 20° across (40 full moons), always overhead |
| **Heat budget** | The Glowside absorbs about 42 PW. Roughly 25 PW must reach the Farside (about 7 trillion tons of refrigeration), which is about 4–5 times Earth's peak poleward heat transport. |
| **Without the loop** | The Farside falls to about 77 K and the CO₂ freezes out. That's atmospheric collapse. |

### HVAC Map

| HVAC part | On the moon |
|---|---|
| Evaporator | The Glowside: blanet heat is absorbed here |
| Condenser | The Farside: heat is radiated to space |
| Supply air | Warm winds flowing toward the Farside at high altitude |
| Return air | Cold, dense air draining back along the ground through mountain passes |
| Refrigerant charge | Atmospheric CO₂ |
| Crankcase heaters | Geothermal brine loops under the Farside glaciers that keep the charge from freezing out |
| Auxiliary heat | Tidal geothermal heat, about 0.5 W/m² |

## Gauge Tables

Give these numbers whenever a tech takes a **Measure** step.

| Reading | Glowside | Terminator | Farside (healthy) | Farside (faulted) |
|---|---|---|---|---|
| Barometer (bar) | 2.0 | 2.0 | 1.9 | 1.6 and falling |
| Air temp (°C) | 45 | 8 | −15 | −40 or colder |
| Wind at the passes | Not applicable | Steady drainage flow | Steady drainage flow | Stagnant behind a blockage |
| Brine supply / return (°C) | Not applicable | 70 / 45 | 70 / 45 | 70 / 68 (no heat delivered) or 30 / 28 (starved) |
| Glacier frost | None | None | Water ice only | Dry white CO₂ frost that smokes when warmed |

A 0.2 bar or larger pressure split across a pass is the tell for a restriction.

## The Fault Chain

The three faults are modular: run them in order, or start at Fault 2 for a
shorter game. The lesson matches real service work: clear the restriction, find
where the charge is going, then find who or what caused it. Don't "add charge"
first.

### Fault 1 — Restricted Return (Ironteeth Pass)

- **Hook:** Farside villages report that the wind has died and the air is
  getting colder.
- **Observe:** snow cornices, still air, frost on the windward side only.
- **Measure:** the pressure across the pass reads 1.95 / 1.70 bar.
- **Confirm:** the office runs `locate_restriction`.
- **Act:** clear the ice dam (Rigging, DC 13) or cut a relief channel
  (Hearth-Lore, DC 15).
- **Verify:** the split falls below 0.05 bar within one Maw-cycle.
- **Complication:** the dam is load-bearing for a rival house's toll bridge.

### Fault 2 — Charge Migrating (Hollowmere Glacier)

- **Hook:** the barometers are still falling after the pass is cleared.
- **Observe:** a glacier is growing fast and its frost smokes under a torch.
- **Measure:** the brine loop reads 30 / 28 °C. The loop is running, but it's
  starved of heat.
- **Confirm:** the office runs `charge_balance` and `loop_flow`.
- **Act:** a temporary fix at the pump house only masks the symptom
  (Hearth-Lore, DC 13). Tracing the header upstream is what leads to Fault 3
  (Gauges, DC 15).
- **Verify:** the brine supply should come back to 70 °C. It won't until Fault 3
  is fixed.
- **Trap:** House Vel'Narath offers to "top off" the air by venting volcanic CO₂
  reserves. Taking the deal ticks the Charge Clock twice, and the Glowside
  starts to overheat.

### Fault 3 — The Bypass (Root Cause)

- **Hook:** someone has tapped the geothermal header upstream of Hollowmere.
- **Observe:** a hidden valve gallery with fresh tool marks and an unlogged
  pipe.
- **Measure:** the flow splits at the gallery, and most of the heat goes to
  Vel'Narath's private hot-spring palace.
- **Confirm:** the office runs `archive` on whose rights the header falls under,
  and `dispatch` for a sealing crew.
- **Act:** a social, stealth, or legal approach (Crew Talk, DC 15), or seize the
  valve gallery (Rigging, DC 17 with an office solution).
- **Verify:** the brine supply recovers to 70 °C and the Farside barometer rises
  0.1 bar per Maw-cycle.

### Sequel Hook — Eccentricity Drift

Tidal heat scales with the square of the moon's orbital eccentricity. The
archive shows that the sibling moon Little Sister is slowly falling out of
resonance, which drains the auxiliary heat over generations. This one is too big
to fix in one session.

## Endings

| Charge Clock at the end | Outcome |
|---|---|
| 0–3 | **Stabilized.** The Farside winds return and the crew earns guild rank. Each player locks one skill. |
| 4–6 | **Recovered, with scars.** One Farside village has to evacuate. The house politics heat up. |
| 7–8 | **Collapse begins.** The Farside freezes over. The next session is a rescue, or a fight to warm the Farside back up. |

## DM Notes on Stability

- Reward crews for stating readings out loud. Treat "1.70 against 1.95 across
  the pass" as better play than "it looks bad."
- When a player skips the Measure step, apply drift calmly and in the fiction:
  their hands shake in the cold and their gauge sense dulls.
- Let the office shine: well-made field reports should feel powerful.

## Physics Sources

- Blanet masses and orbits: [Wada et al., ApJ](https://iopscience.iop.org/article/10.3847/1538-4357/abd40a)
  and [arXiv 2606.06884](https://arxiv.org/html/2606.06884)
- Night-side cold traps and atmospheric collapse: [A&A 2020](https://www.aanda.org/articles/aa/full_html/2020/06/aa37513-20/aa37513-20.html)
  and [ApJ](https://iopscience.iop.org/article/10.3847/1538-4357/ae47f2)
- Earth heat transport for scale: [Fasullo & Trenberth, J. Climate](https://journals.ametsoc.org/view/journals/clim/21/10/2007jcli1936.1.xml)
- Moon stability (Hill sphere): [MNRAS](https://academic.oup.com/mnras/article/516/1/39/6653105)
