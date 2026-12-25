# Specifications

This folder holds the detailed specifications for every part of the Open Modular AV and Control System. CONCEPT.md stays the source of truth for the idea. These files say exactly how each part works.

## How this folder is organized

- parts/: one file per part of the system, numbered in build order.
- registers/decisions.md: the decision register. Every settled choice, with a number, date, reason and the files it affects.
- registers/open-questions.md: smaller questions that do not block writing, each with the default the specs assume.
- reports/: status reports, such as what the control software already does.

## The parts, in order

Status words: planned, drafting, draft, needs decision.

- 00 Conventions: planned reading rules, requirement wording, numbering, accessibility baseline. Status: draft.
- 01 Control column bus: RS-485 polling, discovery cascade, connector, safety rule. Status: draft, with decisions waiting.
- 02 Control blocks: carriers, inserts, buttons, touch-to-identify, catalogue. Status: planned.
- 03 Main controller and outputs. Status: planned.
- 04 Mapping and configuration. Status: planned.
- 05 Control surface displays and wireless. Status: planned.
- 06 Module form factor and joining. Status: planned.
- 07 Module core board. Status: planned.
- 08 Network and timing. Status: planned.
- 09 Discovery and control protocols. Status: planned.
- 10 Power. Status: planned.
- 11 Reliability. Status: planned.
- 12 Hubs and hub software. Status: planned.
- 13 Module catalogue, in groups. Status: planned.
- 14 Smart cables. Status: planned.

## Rules for writing here

- Plain sentences. Short lines. No tables and no drawings made of characters, so a screen reader reads every file cleanly.
- Never describe an unbuilt feature as working. Every part file starts with a status line.
- A choice that changes the design goes in the decision register first, then into the part file.
- Part files say "shall" for a requirement, "should" for a strong preference, and "may" for an option.
- A change to the idea itself goes in CONCEPT.md first, then the README summary, as AGENTS.md requires.
- Specs are documents under CC BY-SA 4.0, like CONCEPT.md.
- Commits need a sign-off line (git commit -s).
