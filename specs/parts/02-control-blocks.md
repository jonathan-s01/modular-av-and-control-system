# 02 Control blocks

Status: detailed draft (the detailed section is at the end of this file). Depends on D-001, D-006, D-008, D-211. Settled by Jonathan on 26 December 2026: D-207, D-209, D-210, D-211. Proposal: D-208 (slot size). Open: Q-011, Q-012, Q-015, Q-016, Q-040 to Q-043. Revised 26 December 2026: the base and top design replaces carriers up to 3 by 3 and fixed fader blocks; see "Bases, slots and tops" at the end.

## Purpose

Defines the physical and functional design of control blocks: sizes, bases and tops, buttons with swappable tops, touch sensing, and the first catalogue of blocks.

## Terms

- Slot: one square cell of the control grid. Its pitch is P. P is not settled: 32 mm is the working value (proposal D-208), 36 mm the fallback. Q-011.
- Base: a smart block that spans one or more slots, with one control board, the bus connectors and a connector at every slot. Formerly called a carrier.
- Top: a swappable part that fills one or more slots of a base: knob, buttons, small display, scribble strip, fader or blank. Formerly called an insert.
- Fixed block: a block that is not made of tops, for example a braille display or a trackball.
- Grid unit, carrier, insert, workhorse block and specialty block are older terms. Where they appear below, read slot, base, top, fixed block.

## Requirements

Mechanical

- 02-R01 Blocks shall be shallow metal units, and whole multiples of the slot pitch P in width and height. Depth is uniform within a depth family (02-R51).
- 02-R02 A fader top shall be one slot wide and several slots tall (02-R53). Two fader tops side by side shall give a comfortable finger spacing.
- 02-R03 Blocks shall mount to a metal backplate or frame that holds alignment.
- 02-R04 The number of bases in a column is set by addressing and power (01-R60), not by a fixed 16. Two columns shall fit in a standard two-gang wall box opening with a wider custom cover plate.
- 02-R05 Parts shall be fastened with standard screws so every block can be repaired.

Carriers and inserts

- 02-R10 Replaced by 02-R100. (Old text: carrier sizes up to 3x3.)
- 02-R11 A base shall have one control board and a connector at every slot. It shall identify the top in each slot and report it through the descriptor (02-R106).
- 02-R12 Tops may be changed at any time. After a change, the block shall report its new layout and the host shall announce it by speech.
- 02-R13 The first set of tops shall include a button top (four small buttons in one slot, or one large button), a knob top, a 60 mm motorised fader top, a 100 mm motorised fader top, a channel display top and a scribble strip top.

Buttons

- 02-R20 A base button shall hold a quality mechanical switch, an RGB light and a standard stem.
- 02-R21 Tops shall press onto the stem. Tops shall include clear caps over printed labels, tactile shapes (dish, dome, bar, cross, arrows, raised numbers, textures, braille), soft rubber, and various shapes and colours.
- 02-R22 The 3D model of the stem interface shall be published so anyone can design, print or mould tops.
- 02-R23 The button light shall never be the only sign of a state.

Touch

- 02-R30 Every knob, fader cap and button shall contain a capacitive touch sensor. Touch shall never change a value.
- 02-R31 A touch shall send a touch event with the control's number. The host announces the function.
- 02-R32 A touched motorised fader shall stop moving at once and release the motor.
- 02-R33 Touch sensing shall detect a bare finger and a finger with a thin glove or skin dryness where practical. The false-touch rate and sensitivity limits are open (Q-012).
- 02-R34 A touch shall be reported within 40 ms of contact: the 20 ms debounce of 02-R71, plus the poll round of part 01. The motor stop of 02-R32 shall use the raw sensor signal, not the debounced one, and shall act within 5 ms.

Controls

- 02-R40 Knobs and encoders shall have an LED ring.
- 02-R41 Motorised faders shall report position with at least 10 bits of resolution and move to a commanded position within 200 ms for a full-travel move.
- 02-R42 Small channel displays shall run on the control bus. Text sent to them shall be limited to 8 lines of 16 characters (Q-013).

First catalogue (names describe function, not look)

Buttons (single large, set of four); knobs and encoders; motorised faders; switches; channel display; timecode and transport display; braille display block; joystick; trackball; motorised knob; pressure pad; proximity sensor; crossfader; touch strip; RS-232 output block; wireless transmitter block.

Each catalogue entry will get its own control list, size in slots, polling data and power draw in a later revision.

## Interfaces

- Part 01: the poll reply carries control changes and touch.
- Part 03: the descriptor lists block type, controls with kind and range, and touch support.
- Part 05: larger displays and the premium tier.

## Accessibility requirements

- Every control shall have a tactile difference from its neighbours where size allows.
- Braille display blocks shall follow the standard 6-dot or 8-dot cell pitch.
- Every block shall be fully usable without seeing its lights.

## Failure behaviour

- A broken touch sensor shall be reported as a fault and the control shall still work, announcing nothing on touch.
- A stuck motor shall be switched off and reported.

## How it will be tested

- Touch latency and false-touch tests on a bench with a finger simulator.
- Top change test: 100 swaps with no wear failure.
- Switchboard simulated device covers the host side of touch preview.

## Open items

- Q-011, Q-012, Q-015, Q-016, Q-040 to Q-043, D-208 (proposal), D-205.

## Alternatives not chosen

- None beyond those in CONCEPT.md section 6.

# Detailed requirements (depth pass, 26 December 2026)

Everything above stays. This section adds numbers, interfaces and tests. Values marked default may change with prototype results.

## Dimensions (slot pitch P, working value 32 mm, D-208 and Q-011)

- 02-R50 Block face width and height shall be n times P minus 0.4 mm, so neighbours have a 0.4 mm total gap. At the working value of 32 mm a 1x1 base face is 31.6 mm square and an 8x4 base is 255.6 by 127.6 mm.
- 02-R51 Block depth behind the face shall be 30 mm for bases with knob, button and display tops and 45 mm for bases that take motorised fader tops. A base belongs to one of the two depth families and declares it. Whether 30 mm leaves room for the jacks under the controls is open (see the slot size check).
- 02-R52 Face plates shall be 2.0 mm aluminium or steel, with a permanent surface treatment that holds up to 100,000 button presses and 10,000 insert changes.
- 02-R53 A fader top shall be 1 slot wide. The 60 mm travel top shall be 3 slots tall and the 100 mm travel top 4 slots tall (96 and 128 mm at 32 mm), which leaves room for the cap and the end stops (D-210). Fader tops need the 45 mm depth family.
- 02-R54 Mounting screws shall be M3, with two per block into the backplate, in a pattern that is the same for every block, so any block fits any position.
- 02-R55 Bases shall be removable from the front with one hex key, without taking other bases off. For this the bridge plugs shall be released from the front first (02-R112).

## Controls in detail

- 02-R60 A knob top shall carry one knob: an optical or magnetic encoder with 24 detents per turn, an LED ring of 16 segments, and a capacitive touch ring on the cap. It occupies one slot.
- 02-R61 A button top shall carry 4 small buttons in a 2 by 2 pattern in one slot, or one large button. Each shall have 1.5 mm travel and 1.5 N actuation force at default. Button actuation shall be distinguishable by feel and by a click sound.
- 02-R62 Every RGB button light shall be dimmable in 256 steps, and the host shall be able to set a global brightness so that lights never dazzle a low-vision user. The default is a medium level.
- 02-R63 Motorised fader tops shall hold position with no motor current when idle, reach any position in 200 ms at full travel, and shall stop within 5 ms of a touch (02-R32).
- 02-R64 Faders shall report 12 bits of position. The host shall treat the lowest bit as noise.
- 02-R65 A touch strip shall report position in 12 bits and up to two simultaneous touches.
- 02-R66 A joystick block shall report two axes at 10 bits each with a centre dead zone adjustable by the host, and a push or a third axis where fitted.
- 02-R67 A braille display block shall carry at least 8 cells of 8 dots, refresh in under 100 ms and have routing buttons above each cell. Cell pitch shall match the common 2.5 mm standard.
- 02-R68 A channel display top shall show 8 lines of 16 characters of text, at least 5 mm tall, and shall have an adjustable contrast and backlight. Large text mode shall give 4 lines of 8 characters at 10 mm.

## Touch in detail

- 02-R70 A touch sensor shall have a defined baseline that the block recalibrates at power-up and every 10 seconds when idle.
- 02-R71 A touch shall be reported only when the signal stays above threshold for at least 20 ms, and released after at least 30 ms below threshold, to avoid false triggers.
- 02-R72 A block shall report a touch event within 10 ms of the debounce time passing and within the poll round of part 01.
- 02-R73 A water drop, a sleeve or a fixed object resting on a control shall not cause a stuck touch. After 30 seconds of continuous touch the block shall recalibrate and report a fault with the control's name.
- 02-R74 The host may set touch sensitivity per block in three levels. The default is middle.

## Identification

- 02-R80 Each block shall have a unique 8-byte serial set at manufacture and never changed.
- 02-R81 Each block shall report a type code (part 03a-P02), hardware revision and firmware version in the discovery cascade.
- 02-R82 An identify message shall flash the block's lights at 2 Hz in white for 5 seconds. The host shall also speak the block's position.

## Power

- 02-R90 Replaced by 02-R120 to R124, which count power per top at 24 V.
- 02-R91 Replaced by 02-R120 to R124.

## Interfaces

- Part 01: poll reply layout shall carry, per control, one change record of 4 bytes: control index, kind, value (2 bytes). Touch changes shall use a 2-byte record.
- Part 03a: the descriptor carries the same control list, plus ranges (03a-P01).

## Faults to detect and report

- Touch sensor stuck, motor stalled, encoder missing pulses, LED open, display not responding, supply low, over-temperature above 70 degrees C. Each shall name the block position and control.

## Tests

- 100,000 press cycle test on buttons. 10,000 insert swap test. 200 ms fader move at all travel positions. Touch tested with bare finger, glove, and with a wet surface. Poll round time tested with 16 bases, and with one 8x4 base full of tops.

## Software still to build

- Block type catalogue in the host, speaking tops, descriptor ranges, display text limits, the slot list in the descriptor (03a-P03).

# Bases, slots and tops (revision 26 December 2026)

Jonathan's design direction (D-211): a smart base carries most of the logic, and tops that swap on it give the controls. This section replaces the 3 by 3 carrier limit and the fixed fader block. Slot size P is a working value of 32 mm only (D-208). Nothing here fixes a size in millimetres.

## Bases

- 02-R100 Base sizes shall run from 1 by 1 slot up to at least 8 by 4 slots (Q-040), in any whole number of slots in between. A base may be wider or taller than the largest standard size only if its descriptor and power budget allow it.
- 02-R101 Every base shall have one RJ45 jack on each of its two side faces, facing the neighbouring bases in a row (01-R40). A base of any size has only one jack on each side.
- 02-R102 A single-slot base shall have room for both jacks, and for one knob, or four small buttons, or one scribble strip, or one small display, on its face.
- 02-R103 Two knob tops or two fader tops in neighbouring slots shall sit comfortably side by side for a finger. A row of 24 fader tops plus the margin of 4 further slots shall be about the size of a comparable mixer. At 32 mm that is 896 mm against 891 mm listed for the Midas M32.
- 02-R104 Slots in a base shall be fully interchangeable: any top that fits the slots it covers works in any position on any base of the same depth family.
- 02-R105 A base shall be one address on the bus (01-R20 and the cascade), however many slots and tops it has.
- 02-R106 A base shall report in the descriptor (03a-P03): its size in slots, its depth family, and for each slot which top is fitted, the top's type, size in slots and controls. A top change shall be reported by the next poll reply and spoken (02-R12).
- 02-R107 A top shall plug into the connector at its first slot. A top that covers several slots shall be fastened mechanically at the others, and the base shall treat the covered slots as taken. The slot connector shall carry: logic supply, ground, a serial link with a select line per slot, an interrupt line, the touch lines, the raw 24 V supply (for motors and displays) and a top identification chip. Pin-out to be set in the hardware files, not here.
- 02-R108 A poll reply from a large base can need more than 24 bytes after a burst of changes. The base shall send what fits in 24 bytes, hold the rest in order, and send it in the next rounds or in an extra slot (01-R14). No change shall be lost. A full state dump after discovery uses separate numbered messages.

## Slot size check (an engineering check of the 32 mm proposal)

I checked the proposal by reasoning and by searching public datasheets. I did not have the drawings of the exact parts, so every figure below is a pointer, not a measurement. Nothing here rules 32 mm out. Three things need a real part drawing.

- Two jacks in a single slot (02-R102). A shielded low-profile right-angle RJ45 jack has a body about 13 to 18 mm long (a Corcom drawing shows 13.08 and 17.78 mm, unlabelled). Two jacks back to back take 26 to 36 mm of a 31.6 mm width. At 13 mm each it fits with about 5 mm to spare. At 17.8 mm it does not. The jacks sit in the rear of the base, below the controls, so the controls stay centred over them. A jack is about 13 mm tall, so the 30 mm depth family may be too shallow and 35 mm may be needed. Q-042 and 02-R51 stay open until a part is chosen.
- Four small buttons in one slot (02-R61). Full-size keyboard switches need about 19 mm each and do not fit. Four caps in 2 by 2 need cells of about 15 mm, which suits low-profile switches. Q-041.
- A 1.3 inch square display (Q-043). I could not find a real 1.3 inch square module. A common 128 by 128 module with an active area of about 27 mm has a panel outline of 33.8 by 34.0 mm, which does not fit a 31.6 mm face. A smaller square panel of about 23 mm active area probably does. This needs a chosen part.
- Faders (02-R53). A motorised fader of 60 mm travel has a body about 80 mm long and one of 100 mm travel about 120 mm (numbers read from an unlabelled drawing, to be confirmed). That fits under 3 and 4 slots of 96 and 128 mm. The width of a motorised fader is well under 32 mm. They need the 45 mm depth for the motor.

If 36 mm is used instead, all three problems ease and a row of 24 faders plus 4 slots becomes 1008 mm.

## Removing a base from a packed panel

- 02-R110 Bridge plugs (01-R40) lie inside the facing jacks of two neighbours with a gap of only 0.4 mm, so a plug cannot be reached from outside. Bases cannot be slid sideways in a packed panel.
- 02-R111 A hex key (02-R55) removes the base but not its neighbours' plugs. Therefore plugs shall be able to be released from the front.
- 02-R112 Default design: a retractable bridge plug. It lives in one jack and a screw or slider reached from the front moves it into the neighbour's jack. Retracting it fully into one jack frees the other base. This uses a few millimetres of the jack length, which counts against the 5 mm spare in the slot size check. A cable of Ethernet type may be used instead for any gap (01-R40). Q-042.

## Power per top

All numbers are carried from the earlier per-block figures at 12 V, converted to 24 V, and need to be measured. At 24 V a column connector carries 3 A, which is 72 W (D-207, 01-R60).

- 02-R120 Every top shall report in its descriptor its typical power and its peak power, in watts, and the length of the peak in milliseconds. Every base shall report its own logic power. The descriptor sum shall be what the planner uses.
- 02-R121 Default figures to design to: base logic 0.5 W typical and 0.8 W at most. A knob or button with its light 0.45 W typical and 1.2 W at most, lights at full brightness. A channel display top or scribble strip 1.0 W typical and 2.0 W at most. A motorised fader 0.3 W when still and 7.2 W peak while it moves, for no more than 200 ms at a time (before: 600 mA at 12 V).
- 02-R122 The planner shall check two sums: the steady sum of all typical figures, and the peak sum with the greatest number of faders that the aggregator allows to move at once. Both shall stay under 72 W at the aggregator, with at least 10 percent spare. The planner shall say plainly which top to remove or which column to split.
- 02-R123 The aggregator shall start fader moves in turns when the peak sum would pass the limit. A move may be started late, but never dropped. With 7.2 W per moving fader, about 7 moves can run together after steady power of 10 W and 10 percent spare (before: 5 on 12 V).
- 02-R124 For a unit that starts several columns, the limit is its own supply input (D-205). The unit shall report its input power and shall refuse more columns than it can feed. Open until module power is decided (D-201).

## Tests

- Bench check of 02-R102 with the real jack, one knob and a 2 by 2 button top at 31.6 mm width, at both depth families.
- Release a bridge plug from the front with the base in a row of 24.
- Power: one 8 by 4 base full of tops, and a row of 24 faders, against 02-R122.

## Open items for this revision

- D-208 (slot size), Q-011, Q-040 to Q-043, D-205.
- CONCEPT.md section 6.2 needs updating before this revision is final (AGENTS.md rule); it waits for Jonathan's go-ahead.
