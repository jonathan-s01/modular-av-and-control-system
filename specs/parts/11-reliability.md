# 11 Reliability

Status: draft.

## Requirements

- 11-R01 Every module shall send a periodic alive message to the hub. If an active stream stops, the hub shall query that module to tell a software fault from a dead module.
- 11-R02 Faults shall be reported by physical position, for example "between module 44 and module 46", by speech and text.
- 11-R03 Standard modules shall rely on short branches, rings and fast fault reports.
- 11-R04 A bypass version shall have an independent watchdog microcontroller that watches the main processor heartbeat, power rails and temperature, and drives a relay that connects the two network ports if the module fails or loses power.
- 11-R05 The bypass relay interrupts power pass-through and makes Gigabit links renegotiate, which can take up to seconds. The spec shall state this and the hub shall tell the user.
- 11-R06 An ultra-reliable version shall duplicate processing and networking in one module, connected to two independent chains, and the hub shall select the healthy stream. A separate splitter device may offer this for an existing module.
- 11-R07 Secure boot, signed firmware, and rollback to the last known good configuration (part 07).
- 11-R08 Faults shall not interrupt unaffected streams.
- 11-R09 Target availability numbers are open (Q-028).

## Accessibility

- A fault shall be spoken, written, and shown on the module LED, never only by light.

## How it will be tested

- Pull-the-plug tests on every module type, with timing measured.
