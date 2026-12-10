# The Charge Is Leaking — Tabletop One-Shot

A modular, system-neutral one-shot. A dark-elf service crew keeps a tidally
locked "cozy moon" habitable. The moon orbits a blanet (a planet orbiting a
supermassive black hole). The moon's climate runs like a planet-sized split
system, and the adventure plays as a service call: observe, measure, confirm
with the office, act, then verify.

> **Fiction, not field guidance.** The HVAC language here is metaphor and
> teaching flavor. Nothing in this module is a procedure, a reference value, or
> authorization for real equipment work. For real work, follow the
> [safety boundaries](../../docs/SAFETY.md), your employer's procedures, and
> manufacturer documentation.

## Files

| File | Who uses it | Purpose |
|---|---|---|
| [Mechanics](mechanics.md) | Everyone | Core roll, Skill Stability, the Diagnostic Loop, clocks |
| [DM sheet](dm-sheet.md) | Game master | World physics, gauge tables, fault chain, DCs, endings |
| [Field tech template](player-field-tech.md) | Field players | Character sheet, stability tracks, field report card |
| [Office template](player-office.md) | Office player | Function library, solution cards, comms and logistics |
| [Printable PDF](The_Charge_Is_Leaking_Sheets.pdf) | Everyone | All five sheets on US Letter, ready to print |

## Table Setup

- **Players:** 2–5 field techs plus 1 office player. The DM can run the office
  for small tables.
- **Length:** 3–4 hours. The fault chain is modular, so you can run one, two, or
  all three faults.
- **Dice:** d20s. Works on its own or alongside any d20 system. Use that
  system's ability modifiers if you like.
- **Print:** use the [printable PDF](The_Charge_Is_Leaking_Sheets.pdf). Print
  one field template (pages 7–8) per field player, the office template (pages
  9–10), and the DM sheet (pages 4–6) for behind the screen. After editing any
  sheet, rebuild the PDF with `python3 tabletop/charge-is-leaking/generate_pdf.py`
  (requires reportlab; fontTools is optional).

## Core Idea in One Line

Skills stay stable when players follow the full diagnostic loop and drift when
they skip steps. The office wins by turning good field reports into working
solutions.
