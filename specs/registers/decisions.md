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

## Settled by Jonathan, 26 December 2026

D-104 Control block connector. Settled: RJ45 with Ethernet cables, as CONCEPT.md says. The October design document's USB-C shaped connector is not used. Note: an RJ45 pin carries about 1.5 A, so one column connector is limited to 3 A. Affects part 01.

D-202 Audio quality target. Settled for the minimum: 48 kHz and 24 bit for every module. Higher tiers (96 kHz and 192 kHz) stay as proposed. Whether 32 bit is used is still open, see D-206 and Q-037. Jonathan likes 32 bit because it avoids digital clipping and is open to alternatives. Affects parts 08 and 13.

D-204 Native audio stream format. Accepted: AES67 compatible, on four requirements from Jonathan: (1) it is open; (2) it works with both the daisy chain and a star layout; (3) it works on regular network switches for small networks; (4) it handles all the timing of the daisy chain. Part 08 section "AES67 coverage" records what AES67 covers and what our design adds. Affects part 08.

D-207 Control column supply voltage. Settled: 24 V, instead of 12 V. At the 3 A connector limit this gives 72 W per column instead of 36 W. The present pinout (two supply pins, two return pins) already gives 3 A. Using all eight wires as power-over-Ethernet does is not possible, because the bus needs four wires for data, enable and signal ground. Affects parts 01, 02, 03, 10.

D-209 Channel display size. Settled: 8 lines of 16 characters. Affects part 02.

D-210 Fader lengths. Settled: 60 mm and 100 mm of travel. Affects part 02.

D-211 Base and top design. Direction stated by Jonathan on 26 December 2026: a smart base carries most of the logic, and its top area holds swappable tops (knob, buttons, screen, fader, scribble strip). One base may span many slots, at least up to 8 by 4. Reason: much less repeated logic. CONCEPT.md section 6.2 describes carriers up to 3 by 3 and fixed fader blocks, so it needs a matching update, which waits for Jonathan's go-ahead (AGENTS.md). Affects part 02, with effects on 01 and 03a.

## Waiting for Jonathan

D-201 Shared power rail between side-by-side modules. Waiting, raised 25 December 2026. Gigabit Ethernet uses all eight RJ45 wires, so the bridge plug has none spare. Options to decide later: separate power contacts beside the RJ45, a PoE-only design, or a different connector for power. Jonathan will decide after the whole system has been analyzed. Affects parts 06, 08, 10.

More waiting items are collected in registers/open-questions.md and in the question batch sent to Jonathan, and move here when answered.



D-203 Module power rail. See D-201. Option C (a hybrid) is the recommendation in part 10.

D-205 Starter units that begin several columns. Waiting, raised 26 December 2026 by Jonathan. The 3 A limit is per column connector, so for a unit that starts several columns the limit is that unit's own supply input and its cooling. To be decided together with module power (D-201). Affects parts 01, 02, 10.

## Proposals (put to Jonathan on 26 December 2026, not decided)

These are recorded as proposals only. The specs do not assume them.

D-206 Proposal (not answered yet): keep 24 bit on the network, use 32-bit float for all processing inside the hub, and offer 32-bit float streams between our own modules as an option, for example for inputs with gain-ranging converters. Plain AES67 does not carry 32-bit float, so such streams would be our own extension and must be labelled so. Related: D-202, Q-037. Affects parts 08 and 13.

D-208 Proposal: a slot (the pitch of the control grid) of 32 mm square, 36 mm as the fallback. Reasoning from the coordinator: 24 slots plus 4 is 896 mm, against 891 mm listed for the Midas M32. Part 02 uses the symbol P for the slot pitch and 32 mm as a working value only. Jonathan has not accepted 25.4 mm (1 inch) or any other value. See part 02, "Slot size check".
