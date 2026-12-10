# Mechanics — The Charge Is Leaking

Fiction only; see the [module README](README.md) and [safety boundaries](../../docs/SAFETY.md).

## Core Roll

Roll **d20 + skill rank (0–3) + Stability effect** against a DC.

| DC | Meaning |
|---|---|
| 10 | Routine, with the right tool in hand |
| 13 | Skilled, under some pressure |
| 15 | Hard: bad conditions or partial information |
| 17 | Expert: needs an office solution or crew help |
| 20 | Heroic: one shot, everything on the line |

**Crew assist:** a second tech who describes how they help gives +2 (maximum +4).

## Skill Stability

Every skill on every sheet has a Stability track. Stability describes how
reliable the skill is right now, not how talented the character is.

| Stability | Effect on rolls with that skill |
|---|---|
| **Drifting** | Roll 2d20 and keep the lower |
| **Steady** | Roll normally (the starting state) |
| **Locked** | Any d20 result below 10 counts as 10 |

**Stability ticks.** Each skill has three tick boxes. Mark a tick when a
**complete Diagnostic Loop** (below) used that skill. On the third tick, step
the skill up one level (Drifting to Steady, or Steady to Locked) and clear the
ticks.

**Drift triggers.** Step a skill down one level when its user:

- acts on a fault before measuring it ("swapping parts on a guess")
- ignores or contradicts an office readback without stating why
- works through a comms blackout with no agreed plan
- hides a mistake. Owning a mistake out loud never causes drift.

**Toolbox talk (recovery).** At a rest, the crew spends a few minutes in
character on what went wrong and what they'll do differently. Each player who
takes part moves one Drifting skill back to Steady. The office player can lead
the talk.

## The Diagnostic Loop

A fault is only fixed for good when the crew completes the loop **in order**.
Players declare each step; the DM calls for rolls where needed.

1. **Observe:** describe the symptom in the fiction (look, listen, feel).
2. **Measure:** take a reading with a gauge or tool. The DM gives a number from
   the gauge tables.
3. **Confirm:** send a field report to the office and get a solution card back.
   The office must read the plan back before the crew acts.
4. **Act:** make the repair roll.
5. **Verify:** take the reading again. A fault isn't cleared until the number
   recovers.

Skipping **Confirm** is allowed when comms are down, but it costs the drift
trigger unless the crew agreed a plan beforehand. Skipping **Verify** leaves the
fault in a "masked" state: it comes back one step worse after the next
Maw-cycle.

## Clocks

The DM tracks two clocks in the open, so players feel the pressure.

**Charge Clock (8 segments).** This is the moon's atmosphere freezing out on the
Farside. Tick it:

- once per Maw-cycle (22 hours) while any fault is active
- once on a failed **Act** roll
- twice if the crew "adds charge" (vents reserve CO₂) before finding the fault

If it fills, atmospheric collapse begins (see the endings on the DM sheet).

**Hearth Clock (6 segments).** This is heat lost from the geothermal brine
loops. It ticks only during Fault 2 and the Fault 3 sabotage. When it fills,
every Farside skill starts the scene Drifting from cold.

## Comms Windows

The office sits in the Terminator Spire and signals with Maw-light heliographs.

| Zone | Comms availability |
|---|---|
| Terminator | Always |
| Farside | Only during Farside Maw-day, about half of each 22-hour cycle |
| Glowside | Always, except the **Hush**: a 76-minute blackout once per cycle while the Maw is eclipsed |

A crew that knows a blackout is coming can lock in a plan with the office ahead
of time. That counts as **Confirm** for the next action.
