# 03 Main controller and outputs

Status: detailed draft (the detailed section is at the end of this file). Depends on D-005, D-103. Open: Q-009, Q-010, Q-016.

## Purpose

Defines the main controller, which holds the mapping and turns control events into outputs, and the hardware protocol between a column and a host.

## Terms

- Main controller: the device that holds the mapping and the outputs.
- Host: software that talks to a column, such as the main controller or Switchboard.
- Descriptor: the message a column sends on connect, listing its blocks.

## Requirements

Protocol

- 03-R01 The host link shall carry CBOR messages with a 4-byte big-endian length prefix and a 64 KiB limit, as in the Switchboard draft (sb-hardware).
- 03-R02 The link shall run over USB serial (CDC) and TCP. USB serial is not yet built in Switchboard.
- 03-R03 On connect the column shall send a descriptor: model, firmware version, protocol version, and every block in physical order with its type, controls, touch support and position names.
- 03-R04 Unknown message types shall be ignored, never treated as errors.
- 03-R05 Messages shall include hello, pair, event, alive, feedback, identify and haptic, with the fields in the Switchboard draft until a numbered revision replaces them.
- 03-R06 Every device shall pair before its events count. The host shows a 6-digit code, the device returns it and stores the token it gets. Hardware pairs as operator, never as admin, and an admin can revoke it.
- 03-R07 A device shall send an alive message at least every 1 second. The host shall treat a device as stopped after 3 missed intervals (Q-010). This is the host-level check. The bus-level check of 01-R12 (3 missed polls, about 15 ms) is separate and is done by the aggregator, which then reports the block fault to the host.
- 03-R08 Added or removed blocks while connected shall send an updated descriptor, and the host shall move its banks and layers to match. Not built yet in Switchboard.

Outputs

- 03-R20 The main controller shall output: USB MIDI, Mackie Control and HUI; USB HID (keyboard, mouse, joystick); MIDI DIN; RS-232; IR; SSH and Telnet commands; OSC and AES70; Matter, Home Assistant and Homebridge; Bluetooth LE and Thread; and the AV hub.
- 03-R21 Small wall-box controllers shall serve one or two columns and connect by Ethernet or another output.
- 03-R22 Several columns may join by Layer 2 Ethernet frames, daisy-chained and optionally in a ring using RSTP. One aggregator may serve several columns (Q-016).

Safety

- 03-R30 A control gateway module on the AV chain shall start a control column anywhere on an AV run, with control and AV traffic on separate VLANs.
- 03-R31 A performance lock shall block dangerous changes. Whole-system snapshot recall shall report, not apply, dangerous parameters.

## Interfaces

- Part 01 for the bus. Part 04 for mapping. Part 09 for OSC and AES70. Part 12 for the hub.
- Software still to build: USB serial transport, live block add and remove, speaking block faults aloud, the standalone controller, inter-aggregator frames.

## Accessibility requirements

- Pairing codes shall be spoken or shown as text on request. All faults are spoken by position.

## Failure behaviour

- Lost host link: blocks keep last values and light indicators show held state. The host announces the loss.
- Bad token: treated as no token.

## How it will be tested

- Switchboard's simulated device, then a Pico-based column on the bench.

## Alternatives not chosen

- MIDI 2.0 Property Exchange for the descriptor.

# Detailed requirements (depth pass, 26 December 2026)

The wire format is in part 03a. This section covers the controller itself.

## Hardware (default)

- 03-R40 The main controller shall have an Ethernet port (1 Gigabit), one USB-C device port for a computer (MIDI and HID), one USB-A host port, and one or more RJ45 control ports for columns. Wall-box controllers shall have one USB-C and one Ethernet port, and no more than two column ports.
- 03-R41 It shall have an RGB status light and a speaker or buzzer for startup, pairing and fault tones. Tones shall be paired with speech from the host so that the sound is never the only signal.
- 03-R42 It shall run from 12 V from the column port supply, or from USB-C power, or from power over Ethernet at 802.3af.
- 03-R43 It shall have a recessed reset button that restores the last good configuration, and a second press held 10 seconds that restores factory settings. A spoken or visible prompt shall confirm before factory reset happens.
- 03-R44 Firmware shall be signed. A bad update shall roll back.

## Outputs in detail

- 03-R50 USB MIDI: class-compliant, with up to 4 virtual cables (ports). Messages sent: note, control change, pitch bend with 14 bits for motorised faders, and system exclusive for device identity.
- 03-R51 Mackie Control and HUI: the controller shall present itself as a Mackie Control unit and, optionally, an extender, with eight faders per column section, touch on every fader, and the scribble strip text from display blocks. Fader position shall use 14-bit pitch bend with touch sent as note on.
- 03-R52 USB HID: keyboard (boot protocol and report protocol), mouse and joystick. Keyboard output shall support held keys, chords and macros of at most 64 key events. A joystick device shall have up to 8 axes and 64 buttons.
- 03-R53 MIDI DIN: 31.25 kilobaud, 5-pin, with a through option on one port.
- 03-R54 RS-232: baud rates from 1200 to 115200, 7 or 8 data bits, parity none, even, odd, 1 or 2 stop bits, with templated strings that insert a control value as text, number or hex.
- 03-R55 Infrared: stored codes in a learned format, with carrier 36 to 40 kHz. A library of common codes shall be published.
- 03-R56 SSH and Telnet: send a stored command and, optionally, read the answer into a variable. Keys and passwords shall be stored encrypted and never shown in text.
- 03-R57 OSC over UDP and TCP. AES70 as controller or device. See part 09.
- 03-R58 Matter, Home Assistant and Homebridge: through the hub bridge (12-R17), or directly on a standalone controller that has a radio.
- 03-R59 Bluetooth LE and Thread: BLE MIDI on the standalone controller, and Thread only for non-real-time control.

## Mapping runtime

- 03-R60 The controller shall run the mapping of part 04 without a host. It shall run up to 256 mapped controls and 1024 mappings with under 5 ms from control event to output at 99th percentile (default).
- 03-R61 The controller shall store at least 16 configurations and recall them by number, name or a control.
- 03-R62 When a host such as Switchboard is connected, the host shall be master and the controller shall pass events to it. When the host leaves, the controller shall use its stored configuration and announce the change.
- 03-R63 The controller shall keep a log of the last 500 events and faults, and shall allow an admin to read it by web page and by text file.

## Control gateway and aggregators

- 03-R70 An aggregator in a controller shall run the bus of part 01 for up to 4 columns when it has that many ports.
- 03-R71 Aggregators linked by Layer 2 shall use an Ethernet type reserved for this project (to be assigned, Q-033), sending the same messages as the host link, in frames of at most 1500 bytes.
- 03-R72 A Layer 2 ring shall use RSTP. A broken ring shall be reported by position as in part 01.
- 03-R73 A control gateway module on the AV chain shall carry control frames on the control VLAN only, and shall not bridge them to other VLANs.

## Security

- 03-R80 The web page and every network service shall require pairing. The default is closed to the network until the person turns on network access (as Switchboard's wizard does).
- 03-R81 Tokens shall be stored hashed in the controller where the controller verifies them, and shall be revocable by an admin.
- 03-R82 A hardware device paired as operator shall not change configuration. Only an admin can.

## Software still to build

- USB serial transport, live block add and remove, the standalone controller and its outputs, Layer 2 aggregator frames, speaking faults.

## Tests

- Event-to-output latency on every output. Mackie compatibility with common DAWs. HID tests on Windows, macOS, Linux, iOS and Android. A pull-the-network test.

## Open items

- Q-033 Ethernet type for aggregator links. Default: a local experimental type until one is registered.
