# 04 Mapping and configuration

Status: draft. Depends on D-009.

## Purpose

Defines how every physical control becomes a parameter change, and the three equal ways to configure it.

## Requirements

Model

- 04-R01 Every physical control is an input. Every controllable parameter anywhere is an output. Logic sits between them.
- 04-R02 The logic shall include banks, layers, modes, focus (spill), groups, VCAs with live membership, and snapshots of the whole system.
- 04-R03 All three configuration methods shall edit one underlying configuration, and a change in one shall appear in the others.

Methods

- 04-R10 The node editor shall be a visual editor similar in spirit to the QLC+ virtual console, with a full list-and-keyboard alternative for every action. Not built yet.
- 04-R11 The plain-text file shall be readable and editable line by line, checked by the hub, with errors spoken or shown as plain sentences with line numbers. Switchboard's text mapping file already exists and is the starting point.
- 04-R12 The wizard shall ask plain questions with numbered options and write the configuration. Switchboard's wizard exists for columns and Stream Decks.
- 04-R13 An optional plain-language description may propose a configuration from the discovered modules. A person shall approve before anything is applied. Not built yet.

Accessibility

- 04-R20 All methods shall support keyboard, screen reader, high contrast and resizable text. No method shall need a drag gesture.

## Interfaces

- Part 03 for events and outputs. Part 09 for discovery.

## Failure behaviour

- A configuration with errors shall not be applied. The last known good configuration stays active.

## How it will be tested

- Round-trip: a configuration written in one method reads identically in the others.

## Open items

- File format versioning. Q-018 will fix a version number scheme.
