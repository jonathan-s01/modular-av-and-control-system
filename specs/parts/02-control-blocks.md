# 02 Control blocks

Status: draft. Depends on D-001, D-006, D-008. Open: Q-011 to Q-016, and the grid size (Q-011).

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
- 02-R34 A touch shall be reported within 10 ms of contact at the poll rate in part 01.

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
