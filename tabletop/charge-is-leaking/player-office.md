# Office Template — The Charge Is Leaking

Fiction only; see the [module README](README.md) and [safety boundaries](../../docs/SAFETY.md).
Rules are in [mechanics](mechanics.md).

You run dispatch from the Terminator Spire. You never touch the equipment.
You turn field reports into **functional solutions**: you take the crew's inputs
and return a working output they can act on.

## Identity

- **Name:** ______________________
- **Office title:** Dispatcher · Archivist · Reckoner · Quartermaster
- **Who I trained under:** ______________________

## Office Skills

Spend **5 ranks**, with a maximum of 3 in any one skill. All skills start
**Steady**.

| Skill | Used for | Rank (0–3) | Stability | Ticks |
|---|---|---|---|---|
| Reckoning | Calculations, loads, rates | ___ | Drifting / **Steady** / Locked | ☐ ☐ ☐ |
| Archive | Records, history, rights, prior faults | ___ | Drifting / **Steady** / Locked | ☐ ☐ ☐ |
| Logistics | Parts, runners, crews, ETAs | ___ | Drifting / **Steady** / Locked | ☐ ☐ ☐ |
| Signals | Comms windows, readbacks, relays | ___ | Drifting / **Steady** / Locked | ☐ ☐ ☐ |

**Office drift trigger:** issuing a solution with no readings ("diagnosing
blind over the heliograph").

## Function Library

When the crew sends a field report, pick a function, roll its skill, and ask the
DM for the output.

**Base DC:** 12. Apply −2 for each blank SRLT field and +2 for a comparison
reading.

| Function | Skill | Inputs needed | Output |
|---|---|---|---|
| `locate_restriction(p_a, p_b, wind)` | Reckoning | Pressure on both sides of a pass, wind | Names the blocked pass and how bad it is |
| `charge_balance(zone_pressures)` | Reckoning | Barometer readings from 2 or more zones | Where the CO₂ is going |
| `loop_flow(supply, return, pump)` | Reckoning | Brine temperatures and pump state | Whether the loop is starved, stalled, or healthy |
| `heat_load(zone)` | Reckoning | The zone and its temperature | The tons of heat needed to recover it |
| `archive(question)` | Archive | A specific question | Rights, history, prior incidents |
| `dispatch(part_or_crew, zone)` | Logistics | What's needed, and where | ETA in Maw-cycles |
| `comms_window(zone)` | Signals | The zone | The next contact window and the next blackout |

## Solution Card

Fill one in for every solution you send, then read it back to the crew before
they act.

| Field | Entry |
|---|---|
| Function run | |
| Inputs received | |
| Output | |
| Confidence | **Solid** (roll beat DC by 5+) / **Probable** (beat DC) / **Guess** (missed DC) |
| Recommended action | |
| Verify by | The reading that proves it worked |
| Readback confirmed | ☐ yes, crew lead read it back |

**Card effects:** a **Solid** card gives the field tech advantage on the Act
roll. A **Probable** card lets them roll normally. A **Guess** gives no bonus,
and the DM may hide a complication in it.

## Office Resources (per session)

- **Runners:** ☐ ☐ ☐. Spend one to deliver a part or a message during a comms
  blackout.
- **Archive favors:** ☐ ☐. Spend one to auto-succeed on a single `archive` call.
- **Spire reserve:** ☐. Spend it to reroll any office roll once.

## Comms Log

| Maw-cycle | Zone | Window open? | Report received | Card sent |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |
