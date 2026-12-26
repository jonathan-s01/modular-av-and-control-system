# 02 Control blocks

Status: detailed draft (the detailed section is at the end of this file). Depends on D-001, D-006, D-008. Open: Q-011 to Q-016, and the grid size (Q-011).

## Purpose

Defines the physical and functional design of control blocks: sizes, carriers and inserts, buttons with swappable tops, touch sensing, and the first catalogue of blocks.

## Terms

- Grid unit: the basic size of a block, default 25.4 mm (1 inch). Q-011 may change it to a value up to 38 mm.
- Carrier: a smart blank block with one control board and several sockets.
- Insert: a simple part that plugs into a carrier socket: knob, button, small display or blank.
- Workhorse block: a fixed block with a set of controls.
- Specialty block: a block with one large control.

## Requirements

Mechanical

- 02-R01 Blocks shall be shallow metal units of one depth, and whole multiples of the grid unit in width and height.
- 02-R02 Faders shall be one unit wide and several units tall. Two fader blocks side by side shall give a comfortable finger spacing.
- 02-R03 Blocks shall mount to a metal backplate or frame that holds alignment.
- 02-R04 A column shall hold up to 16 blocks. Two columns shall fit in a standard two-gang wall box opening with a wider custom cover plate.
- 02-R05 Parts shall be fastened with standard screws so every block can be repaired.

Carriers and inserts

- 02-R10 Carrier sizes shall include 1x2, 1x3, 1x4, 2x2, 2x3 and 3x3 grid units.
- 02-R11 A carrier shall have one control board and several sockets. It shall identify each insert type in each socket and report it through the poll reply.
- 02-R12 Inserts may be changed at any time. After a change, the block shall report its new layout and the host shall announce it by speech.
- 02-R13 The set of workhorse blocks shall include 4 buttons, 4 knobs, and 1 or 4 motorised faders.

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

Each catalogue entry will get its own control list, size, polling data and power draw in a later revision.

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
- Inserts change test: 100 swaps with no wear failure.
- Switchboard simulated device covers the host side of touch preview.

## Open items

- Q-011 to Q-016.

## Alternatives not chosen

- None beyond those in CONCEPT.md section 6.

# Detailed requirements (depth pass, 26 December 2026)

Everything above stays. This section adds numbers, interfaces and tests. Values marked default may change with prototype results.

## Dimensions (default grid unit 25.4 mm, Q-011)

- 02-R50 Block face width and height shall be n times the grid unit minus 0.4 mm, so neighbours have a 0.4 mm total gap. A 1x1 block face is 25.0 mm square.
- 02-R51 Block depth behind the face shall be 30 mm for knob, button and display blocks and 45 mm for motorised fader blocks. Depth is uniform within each of the two families.
- 02-R52 Face plates shall be 2.0 mm aluminium or steel, with a permanent surface treatment that holds up to 100,000 button presses and 10,000 insert changes.
- 02-R53 A fader block shall be 1 unit wide and 4 units tall by default, with 60 mm of travel. A long version 1 unit wide and 5 units tall shall have 100 mm of travel (Q-014).
- 02-R54 Mounting screws shall be M3, with two per block into the backplate, in a pattern that is the same for every block, so any block fits any position.
- 02-R55 Blocks shall be removable from the front with one hex key, without taking other blocks off, once the neighbouring bridge plugs are released.

## Controls in detail

- 02-R60 A knob block shall carry 4 knobs by default, each an optical or magnetic encoder with 24 detents per turn, an LED ring of 16 segments, and a capacitive touch ring on the cap.
- 02-R61 A button block shall carry 4 buttons by default, each with 1.5 mm travel and 1.5 N actuation force at default. Button actuation shall be distinguishable by feel and by a click sound.
- 02-R62 Every RGB button light shall be dimmable in 256 steps, and the host shall be able to set a global brightness so that lights never dazzle a low-vision user. The default is a medium level.
- 02-R63 Motorised fader blocks shall hold position with no motor current when idle, reach any position in 200 ms at full travel, and shall stop within 5 ms of a touch (02-R32).
- 02-R64 Faders shall report 12 bits of position. The host shall treat the lowest bit as noise.
- 02-R65 A touch strip shall report position in 12 bits and up to two simultaneous touches.
- 02-R66 A joystick block shall report two axes at 10 bits each with a centre dead zone adjustable by the host, and a push or a third axis where fitted.
- 02-R67 A braille display block shall carry at least 8 cells of 8 dots, refresh in under 100 ms and have routing buttons above each cell. Cell pitch shall match the common 2.5 mm standard.
- 02-R68 A channel display block shall show 8 lines of 16 characters of text, at least 5 mm tall, and shall have an adjustable contrast and backlight. Large text mode shall give 4 lines of 8 characters at 10 mm.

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

- 02-R90 A block shall draw no more than 150 mA at 12 V with all lights at default brightness and 400 mA with all lights and motors at maximum, except faders. A motorised fader block may draw up to 600 mA peak for no more than 200 ms.
- 02-R91 A column of 16 default blocks shall therefore need under 3 A at 12 V. The aggregator shall be rated for 3 A, as part 01 states, so columns with motorised faders need the budget check of 01-R60.

## Interfaces

- Part 01: poll reply layout shall carry, per control, one change record of 4 bytes: control index, kind, value (2 bytes). Touch changes shall use a 2-byte record.
- Part 03a: the descriptor carries the same control list, plus ranges (03a-P01).

## Faults to detect and report

- Touch sensor stuck, motor stalled, encoder missing pulses, LED open, display not responding, supply low, over-temperature above 70 degrees C. Each shall name the block position and control.

## Tests

- 100,000 press cycle test on buttons. 10,000 insert swap test. 200 ms fader move at all travel positions. Touch tested with bare finger, glove, and with a wet surface. Poll round time tested with 16 blocks.

## Software still to build

- Block type catalogue in the host, speaking inserts, descriptor ranges, display text limits.
