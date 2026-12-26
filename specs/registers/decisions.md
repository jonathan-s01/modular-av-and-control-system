# Decision register

Every settled choice and every choice waiting on Jonathan. Numbers are never reused. Status is one of: settled, provisional (specs assume it, easy to change), waiting (needs Jonathan before the spec can be final).

Entry form: number, title, status, date, decision, reason, files affected.

## Settled (taken from CONCEPT.md, published 13 November 2026)

D-001 One cable type. Settled. Ethernet RJ45 is the universal connector for both the AV system and the control surface. Reason: one cable for everything. Affects parts 01, 06, 08.

D-002 Module size. Settled. 1U high (44.45 mm), about 200 mm deep, about 37.3 mm wide, 12 across a 19-inch rack. Affects part 06.

D-003 Module chaining. Settled. A small managed switch with at least three ports in every module; daisy chain; branches from a hub; optional ring with RSTP. Affects parts 07, 08.

D-004 Timing and media. Settled. PTP (IEEE 1588), RTP over UDP, AES67 compatible where practical. Affects part 08.

D-005 Control protocols. Settled. OSC for simple control and AES70 for professional control. Affects parts 09, 03.

D-006 Control column bus. Settled. RS-485 polled by an aggregator, with a discovery cascade by a dedicated enable line. Affects part 01.

D-007 Safety rule. Settled. No power and no bus driver on a control connector until the block confirms it is connected to another device of this system. Affects part 01.

D-008 Touch on every control. Settled. Every knob, fader cap and button has a capacitive touch sensor that announces its function without changing anything. Affects parts 02, 03.

D-009 Three configuration methods. Settled. Node editor, plain-text file and wizard, all equal. Affects part 04.

D-010 Licences. Settled. Documents CC BY-SA 4.0, software GPL-3.0-or-later, hardware CERN-OHL-S-2.0. Affects all parts.

D-011 Date of first public disclosure. Settled 25 December 2026, by Jonathan. November 13, 2026. The October 23 date in older copies was never published. Affects CONCEPT.md (no change).

## Provisional (the specs assume these until Jonathan says otherwise)

D-101 Specs live in specs/ in this repository, one file per part, plus these registers. Provisional, 25 December 2026.

D-102 Where CONCEPT.md lists variants, each spec picks one baseline and keeps the rest in an "alternatives not chosen" section. Provisional. Reason: a build needs one answer; the defensive disclosure still keeps the alternatives.

D-103 The existing Switchboard hardware protocol draft (sb-hardware) is the starting point for the control hardware protocol. Provisional. Reason: it already exists and passes its simulated tests.

## Waiting for Jonathan

D-201 Shared power rail between side-by-side modules. Waiting, raised 25 December 2026. Gigabit Ethernet uses all eight RJ45 wires, so the bridge plug has none spare. Options to decide later: separate power contacts beside the RJ45, a PoE-only design, or a different connector for power. Jonathan will decide after the whole system has been analyzed. Affects parts 06, 08, 10.

More waiting items are collected in registers/open-questions.md and in the question batch sent to Jonathan, and move here when answered.

D-104 Control block connector. Waiting, raised 25 December 2026. CONCEPT.md says RJ45 with Ethernet cables. The October design document called USB-C shaped connectors the decided design. Specs follow CONCEPT.md (RJ45) until Jonathan says otherwise. Note from review: an RJ45 pin carries about 1.5 A, so a column is limited to 3 A. A USB-C shaped connector allows 5 A and more ground pins, but long cables then need care. Affects part 01.

D-202 Audio quality target. Waiting. CONCEPT.md does not set a sample rate. The earlier design conversation asked for 192 kHz at 32 bit. Proposal: 48 kHz and 24 bit baseline for every module, 96 kHz and 192 kHz as higher tiers. Affects parts 08 and 13.

D-203 Module power rail. See D-201. Option C (a hybrid) is the recommendation in part 10.

D-204 Native audio stream format. Provisional. AES67 compatible, as recommended in the older design document. Affects part 08.
