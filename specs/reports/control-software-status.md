# Control software status

Source: the Mix Control for All repository, called Switchboard, read on 25 December 2026 at branch claude/project-thread-9f01hp. Its own notes say nothing has been tested on real hardware. Everything below was tested only against simulated devices.

## What already exists and matches the control surface idea

- Hardware protocol draft, crate sb-hardware (about 1,000 lines). Covers the block descriptor in physical order, touch on every control, CBOR messages with a four-byte length, unknown messages ignored, conversion to surface events and feedback, and fault reports by physical position.
- Pairing for hardware. The server shows a code, the device returns it, gets a token, and sends the token in later hellos. Hardware pairs as operator, never as admin.
- Touch to identify, as spoken preview on touch.
- Faults by position, for example "Column 1, block 2 stopped responding, between block 1 and block 3".
- Banks, layers, focus and shared variables in the mapping logic.
- Whole-system snapshots with a two-step recall and protection for dangerous parameters.
- Guided surface setup wizard that covers modular control columns, with command line and web screens.
- Text mapping file and JSON configuration, plus a list-based editor.
- Drivers for AES70, OSC, MIDI, DMX, Home Assistant, Companion, and mixers. These cover part of the third-party control list.
- Surfaces such as Stream Deck, iPad MIDI and Mackie Control.

## What is not built yet, from the software side

- USB serial transport for control columns. Only TCP exists.
- Following blocks that are added or removed while connected. Layers and bank do not yet move.
- Speaking block faults through the announcement engine. Faults are detected but not announced.
- Any real wire detail. Field names, length limit, message set and heartbeat times are drafts. The heartbeat interval and timeout are unset.
- Whether MIDI 2.0 Property Exchange stays an alternative is undecided.
- Block-level firmware and the RS-485 bus. The software only sees the column as one device.
- The column aggregator and its discovery cascade: serial numbers, addresses and order.
- Layer 2 aggregator-to-aggregator links and ring protection.
- Wireless transmitter block link.
- Output mappings that the main controller should perform on its own, without Switchboard: USB MIDI, Mackie, HID, MIDI DIN, RS-232, IR, SSH, Telnet, Matter, Bluetooth LE, Thread. Switchboard covers some of these through drivers, but the standalone controller does not exist.
- AES70 and mDNS discovery of real modules. Needs a real hub.
- A node editor, the third configuration method. The list editor exists, not a node editor.
- Describing a layout in plain language to get a proposed configuration.
- iPad screens for snapshots and for the surface wizard.
- Android, Windows and TV clients, on hold by the owner.
- A purpose-built display panel and the Android tablet display lock-down app.

## What this means for the specs

- Part 01 and part 03 take the existing draft protocol as the starting point and fix what it leaves open.
- Software-side work still needed is listed per part, in the section called interfaces to other parts.
