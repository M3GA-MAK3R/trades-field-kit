# Contributing to Trades Field Kit

Thanks for helping make field work better for trades professionals. This guide covers how to contribute new calculators, checklists, diagrams, and reference content.

## Quick Start

1. Fork the repo
2. Create a branch: `git checkout -b add-shr-calculator`
3. Make your changes
4. Commit: `git commit -m "Add sensible heat ratio calculator"`
5. Push: `git push origin add-shr-calculator`
6. Open a Pull Request

## What We Accept

- New Python calculators (superheat, subcooling, psychrometrics, duct sizing, etc.)
- Field checklists for procedures not yet covered
- Mermaid or SVG diagrams for HVAC/electrical/plumbing
- Corrections to reference values (with source citations)
- Translations of checklists/templates
- New umbrella panel suggestions

## Safety First

All contributions must:
- Include a safety warning where relevant (de-energize, capacitor discharge, etc.)
- Cite sources for technical values (manufacturer manuals, NEC, OSHA, ASHRAE)
- Use "verify against manufacturer specs / local code" language for code-sensitive items
- Do not provide live electrical testing instructions; warnings or PPE do not
  substitute for qualification, authorization, or approved procedures

## Calculator Guidelines

- Python 3.10+, no external dependencies (stdlib only)
- Include `--help` and argparse with clear descriptions
- Output a formatted result with units and limitations; do not label a result
  normal/high/low without an applicable, cited equipment-specific target
- Cite numeric data sources and reject unsupported ranges instead of silently
  clamping or extrapolating
- End with a "verify with manufacturer specs" disclaimer
- Add regression tests for known values, boundaries, and invalid inputs
- Test before submitting: `python3 -m unittest discover -s tests -v`
- Smoke-test the changed calculator's `--help` and documented examples

## Checklist Guidelines

- Markdown format
- Use `- [ ]` for task/learning prompts, not as proof of competence, compliance,
  or authorization; discussion aids can use questions instead
- Group by step (thermostat → power → outdoor unit → refrigerant → airflow)
- Include a readings table template where relevant

## Diagram Guidelines

- Use Mermaid syntax for flowcharts and process diagrams
- Use ASCII art for simple schematic-style diagrams in umbrella panels
- Label all components and flow direction
- Include a component reference table below diagrams

## Collaborating from the Field

You do not need to write code to help. Most useful contributions start as one
tech telling another what worked.

- **Share a method, credit the source.** If a video, mentor, or manual taught
  you something (like the [FIXER framework](docs/field-checklists/fixer-framework.md)),
  open a Feature / Reference Request with the idea and where it came from.
- **Report what was wrong or missing.** A field issue saying "this checklist
  skipped X" is a real contribution.
- **Review before you write.** Read open issues and pull requests; a comment
  from someone who has done the work is worth a lot.
- **Keep it sanitized.** No customer names, addresses, site photos, or
  completed job records. Describe the situation, not the job.
- **Small and steady.** One tip, fix, or review at a time beats a big rewrite.

Met someone on a job or through a video who knows something this kit doesn't?
Send them the [contribute link](https://github.com/M3GA-MAK3R/trades-field-kit/issues/new/choose)
and ask for one tip. Credit them in `references/sources.md` if they want it.

## Code of Conduct

Be respectful. This is a community for trades professionals helping each other. No gatekeeping — we welcome techs at all experience levels.

## Questions?

Open an issue with the "Feature / Reference Request" template.
