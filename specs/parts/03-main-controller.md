# 03 Main controller and outputs

Status: draft. Depends on D-005, D-103. Open: Q-009, Q-010, Q-016.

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
- 03-R07 A device shall send an alive message at least every 1 second. The host shall treat a device as stopped after 3 missed intervals (Q-010).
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
