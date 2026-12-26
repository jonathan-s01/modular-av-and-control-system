# 03a Host protocol wire format

Status: detailed draft. Extends part 03. Version 1 below matches what Switchboard's sb-hardware crate speaks today, read on 26 December 2026. Version 2 proposals are marked proposed and are not built.

## Framing

- 03a-R01 Each message is one CBOR map. Before it goes a 4-byte unsigned big-endian length of the CBOR bytes.
- 03a-R02 The largest message body is 65,536 bytes. A longer length shall close the link.
- 03a-R03 Maps are keyed by text. Every message has the key "t" (message type, snake_case text). Unknown types shall be ignored. Unknown keys in a known type shall be ignored.
- 03a-R04 Floating point values are 64-bit. A position is 0.0 to 1.0 and the host clamps out-of-range values.

## Order of a session

1. Transport opens (USB serial or TCP, default listen address 127.0.0.1:7340).
2. Device sends hello with its descriptor, and its token if it has one.
3. If the token is missing or wrong, host sends pair_required with a sentence to show or speak. A person reads the 6-digit code from the host and enters it on the device. The device sends pair with the code.
4. Host sends paired with a token, or refused with a sentence. The device stores the token like a password.
5. Normal traffic: events from the device, alive from each block, feedback and identify and haptic from the host.
6. Either side may close at any time. A device shall reconnect and send hello with its token.

## Device to host messages (version 1)

- hello: descriptor, optional token.
- pair: code.
- event: control (global control ID) and input.
- alive: serial of the block that is alive.

Input kinds, key "k": touch, release, position (v, 0.0 to 1.0), turn (v, whole steps, negative for anticlockwise), press, unpress.

## Host to device messages (version 1)

- pair_required: text.
- paired: token.
- refused: message.
- feedback: control and out. Out kinds: position (v), led (on), text (s).
- identify: serial. Flash that block's light.
- haptic: control. A short vibration if supported.

## Descriptor (version 1)

Keys: version (whole number, 1), model, firmware, columns. Columns is a list of columns, each a list of blocks in physical order from the first block. A block has serial, name, and controls. A control has id (unique in the block), type (fader, knob, encoder, button, jog), touch (true or false), feedback, display, and an optional place such as "left".

Rules the host applies: version shall match. Every fader, knob, encoder and button shall report touch true. Control IDs shall be unique. A block shall have at least one control. A bad descriptor is refused with a plain sentence.

Global control IDs are built from column number, block position and control ID. Switchboard also numbers controls by kind across the whole device in physical order (fader1, fader2, button1).

## Gaps in version 1 and proposed fixes (version 2, proposed)

- 03a-P01 The descriptor has no resolution or range. Add range and steps per control, so a fader reports its bit depth and a knob its detents.
- 03a-P02 The descriptor has no block type code. Add a numeric type matching part 02 catalogue entries so the host can load defaults.
- 03a-P03 The descriptor has no slot or top report for bases (02-R105, 02-R106). Add a list of slots, each with its top type and its controls, per base.
- 03a-P04 The control type list lacks joystick, trackball, touch strip, pad, display and braille cell. Add them as types, with axis counts.
- 03a-P05 alive carries only a serial. Add health (one byte as in 01-R11), supply voltage and fault flags, so power faults reach the host.
- 03a-P06 There is no message for blocks added or removed while connected (03-R08). Add descriptor_update with the same shape as the descriptor, sent whenever the order or set of blocks changes.
- 03a-P07 There is no capability negotiation. Add "caps" to hello, listing what the device supports (for example haptic, braille, motor).
- 03a-P08 Text feedback has no length limit. Limit by the display's declared lines and columns, and truncate with a trailing mark.
- 03a-P09 There is no error message from device to host. Add fault with a code, a block serial and a sentence.
- 03a-P10 Heartbeat times are unset in the crate. Default: alive every 1000 ms per block, stopped after 3 missed (Q-010).
- 03a-P11 Tokens have no expiry. Add a revoke message and an optional expiry.
- 03a-P12 The hello has no firmware update path. Add a signed update transfer (part 07).

## Fault announcements

Faults shall be spoken in this form: "Column 1, block 2 stopped responding, between block 1 and block 3". Switchboard detects these today through its Liveness check, and does not yet speak them through the announcement engine.

## Test vectors

Each message type shall have a published example in CBOR diagnostic notation under specs/vectors/ (to be written). The Switchboard crate's tests are the reference until then.
