# Specifications

This folder holds the detailed specifications for every part of the Open Modular AV and Control System. CONCEPT.md stays the source of truth for the idea. These files say exactly how each part works.

## How this folder is organized

- parts/: one file per part of the system, numbered in build order.
- registers/decisions.md: the decision register. Every settled choice, with a number, date, reason and the files it affects.
- modules/: one sheet per catalogue module, made by tools/make_module_sheets.py.
- registers/open-questions.md: smaller questions that do not block writing, each with the default the specs assume.
- reports/: status reports, such as what the control software already does.

## The parts, in order

Status words: planned, outline, draft, detailed. An outline has the requirements but not yet the numbers, interfaces and tests. A detailed part is ready to build from. On 26 December 2026 every part file has a detailed section. The 58 module sheets in modules/ are still outlines.One decision about power (D-201 and D-203) is waiting for Jonathan, with D-205 (starter units with several columns) to be decided with it. D-104, D-202 and D-204 were settled on 26 December 2026. Two proposals (D-206, D-207) are with Jonathan.

- 00 Conventions: reading rules, requirement wording, numbering, accessibility baseline. Status: draft.
- 01 Control column bus: RS-485 polling, discovery cascade, connector, safety rule. Status: detailed draft. D-104 settled (RJ45).
- 02 Control blocks: bases and swappable tops (up to 8 by 4 slots), buttons, touch-to-identify, per-top power, catalogue. Status: detailed draft.
- 03 Main controller and outputs. Status: detailed draft.
- 03a Host protocol wire format. Status: detailed draft.
- 04 Mapping and configuration. Status: detailed draft.
- 05 Control surface displays and wireless. Status: detailed draft.
- 06 Module form factor and joining. Status: detailed draft, with power joining waiting on D-201.
- 07 Module core board. Status: detailed draft.
- 08 Network and timing. Status: detailed draft.
- 09 Discovery and control protocols. Status: detailed draft.
- 10 Power. Status: detailed draft, with the rail waiting on D-201.
- 11 Reliability. Status: detailed draft.
- 12 Hubs and hub software. Status: detailed draft.
- 13 Module catalogue, in groups. Status: detailed draft, with 58 module sheets in modules/ that are outlines.
- 14 Smart cables. Status: detailed draft.

## Rules for writing here

- Plain sentences. Short lines. No tables and no drawings made of characters, so a screen reader reads every file cleanly.
- Never describe an unbuilt feature as working. Every part file starts with a status line.
- A choice that changes the design goes in the decision register first, then into the part file.
- Part files say "shall" for a requirement, "should" for a strong preference, and "may" for an option.
- A change to the idea itself goes in CONCEPT.md first, then the README summary, as AGENTS.md requires.
- Specs are documents under CC BY-SA 4.0, like CONCEPT.md.
- Commits need a sign-off line (git commit -s).
