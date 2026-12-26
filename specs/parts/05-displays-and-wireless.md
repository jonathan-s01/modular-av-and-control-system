# 05 Control surface displays and wireless

Status: draft.

## Requirements

- 05-R01 Small channel displays shall run on the control bus (part 02).
- 05-R02 Larger displays shall be Android tablets running the hub's web interface in a locked-down app over Ethernet, so TalkBack works. The first versions use certified tablets with grid-sized mounts.
- 05-R03 A later purpose-built panel shall have no battery or camera and shall use wired Ethernet.
- 05-R04 A premium tier shall put displays around controls, behind buttons and on knob tops.
- 05-R05 A wireless transmitter block shall serve one or two columns. The first link shall be Bluetooth LE MIDI. A later custom low-latency 2.4 GHz link shall use AES70 messages.
- 05-R06 Thread shall not carry real-time fader data.
- 05-R07 A wireless link shall pair with the same code process as part 03, and shall announce lost links by speech.
- 05-R08 Round-trip latency on the custom link shall be under 10 ms at a 99th percentile. The target is open (Q-019).

## Accessibility

- A tablet display shall be fully usable with TalkBack and never be the only way to reach a function.

## Failure behaviour

- On wireless loss, controls hold their last value and the host announces the loss.

## Open items

- Tablet model certification list. Display app not built.

## Long-term direction

A surface that is a visual display, a tactile and braille display and a haptic surface at once.
