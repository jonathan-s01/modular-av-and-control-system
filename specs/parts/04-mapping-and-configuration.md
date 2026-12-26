# 04 Mapping and configuration

Status: detailed draft (the detailed section is at the end of this file). Depends on D-009.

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

# Detailed requirements (depth pass, 26 December 2026)

The existing Switchboard text mapping file and wizard are the starting point. Details of their format are in the Mix Control for All repository under spec and docs/ai-mappings.

## Model

- 04-R30 A mapping connects one input to one or more outputs through zero or more steps. Steps are scale, curve, threshold, toggle, delay, and condition.
- 04-R31 Every input has an ID of the form column, block, control. Every output has a path naming a device and a parameter, such as an AES70 object, an OSC address or a MIDI message.
- 04-R32 Banks are windows over a list of channels. A bank has a size, a step and a wrap rule. Moving a bank shall be spoken ("Faders 9 to 16").
- 04-R33 Layers swap the meaning of all controls at once. A layer has a name and a spoken announcement.
- 04-R34 Modes change the meaning of a section only.
- 04-R35 Focus follows touch or selection. Touching any control of a channel shall select that channel, and a detail section shall show it.
- 04-R36 Groups and VCAs shall have members that can be changed live. A VCA shall scale members in decibels and report the result.
- 04-R37 Variables shall be named and shared between mappings. Values are number, text or true or false.
- 04-R38 Snapshots shall store chosen parameters across all devices, and shall recall in two steps (plan, then apply) with dangerous parameters never changed by recall.

## Plain-text file

- 04-R40 The file shall be UTF-8 text with one statement per line. Blank lines and lines starting with a hash are ignored.
- 04-R41 A statement shall be readable aloud as a sentence. For example: "map fader 1 of column 1 to channel 1 level".
- 04-R42 Every error shall be reported with the file name, line number, the word that failed and a plain sentence on how to fix it.
- 04-R43 The first line shall name the format and a version number (Q-018). The hub shall refuse a newer version and offer to upgrade an older one.
- 04-R44 A check command shall validate a file without applying it. It shall be available on the device, by web page and on the command line.
- 04-R45 Saving shall keep the previous version in a backups folder, with up to 20 copies.

## Wizard

- 04-R50 The wizard shall be a state machine of questions with numbered answers and shall work in speech, text and touch.
- 04-R51 Back and start again shall always work. A wrong answer shall repeat the question with a plain reason.
- 04-R52 The wizard shall end by showing the file it wrote and asking whether to apply it.
- 04-R53 It shall never open a network port unless the person chooses it.
- 04-R54 It shall cover Mackie surfaces, Stream Decks, modular control columns, and audio modules. The audio module questions are not built yet.

## Node editor

- 04-R60 The node editor shall show inputs, steps and outputs as nodes. Every node, port and wire shall be reachable by keyboard and speech, and shall have a list view that offers the same actions.
- 04-R61 Connecting nodes shall be done by choosing a source and a destination from lists, never by drag only. Drag shall also work.
- 04-R62 Changes shall be undoable, at least 100 steps, and any change that leaves errors shall be kept in the session and not saved.
- 04-R63 The editor shall write the plain-text file, and the plain-text file shall load into the editor, without loss.

## Plain-language layout (optional)

- 04-R70 A person may describe a layout in words. The system shall propose a configuration from discovered modules and shall show it as text and as a plan. Nothing shall be applied until the person approves.
- 04-R71 The proposal shall list assumptions in plain words, for example "I assumed the left four faders are channels 1 to 4".

## Safety and locking

- 04-R80 A performance lock shall block configuration changes and dangerous parameters during a show.
- 04-R81 Dangerous parameters (for example main mute) shall be named in the file with a flag and shall need a second confirmation to change.

## Tests

- Round trip between the three methods. 50 sample files checked, including bad ones. A screen reader test for the node editor with VoiceOver, TalkBack, NVDA and Orca.

## Software status

- Built in Switchboard: text mapping, wizard for columns and Stream Decks, snapshots, banks, layers, focus. Not built: node editor, plain-language proposals, audio module wizard.
