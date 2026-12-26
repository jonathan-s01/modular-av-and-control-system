# 00 Conventions

Status: draft. Applies to every other part file.

## Requirement wording

- Each requirement has an identifier made of the part number and a counter, for example 01-R12. Identifiers are never reused. A removed requirement keeps its number and is marked removed.
- "Shall" means required. "Should" means expected unless there is a reason. "May" means allowed.
- A requirement states one thing that can be tested. Where a number matters, the number is written out with its unit.

## Part file layout

Every part file has these sections in this order.

1. Status line and the decisions it depends on (by register number).
2. Purpose in two or three sentences.
3. Terms used.
4. Requirements, grouped by topic.
5. Interfaces to other parts.
6. Accessibility requirements for this part.
7. Failure behaviour: what happens when something goes wrong.
8. How it will be tested.
9. Open items: each links to a register entry or an open question.
10. Alternatives not chosen, kept from CONCEPT.md.

## Units and numbers

- Millimetres for length, with inches in brackets only where a standard uses inches.
- Hertz, bits per second, volts, amperes and watts are written out in full the first time and abbreviated after.
- Byte order on the wire is big-endian unless a part says otherwise.

## Accessibility baseline for every part

- Every function reachable by a person using a screen reader, by touch, or by keyboard.
- Nothing is conveyed by colour or light alone. Every light state has a spoken or text equivalent.
- Every physical control has a distinct touch shape or texture where size allows, and announces its function when touched.
- Messages are plain sentences that name a function or a position, never a printed label or a look.
- Configuration is never possible only through a visual or drag interface.

## Source of truth between repositories

- CONCEPT.md describes the idea. These specs describe the design.
- The Switchboard software lives in the Mix Control for All repository. It already speaks a draft of the control hardware protocol. Part 03 records where it matches this spec and where it differs.
