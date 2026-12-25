# Review of older reference material

Source: the October 2026 design conversation, its consolidated design document, and the concept disclosure in Word and PDF. Copies are kept locally in reference-originals/, which git ignores because this repository is public and the longer conversation was not written for publication.

## Where the older material disagrees with CONCEPT.md

- Control block connector. The consolidated design document says the decided design is USB-C shaped connectors carrying RS-485, with an Ethernet ring between aggregators. CONCEPT.md says RJ45 with ordinary Ethernet cables, and lists USB-C shaped connectors as an alternative. The specs follow CONCEPT.md for now. See D-104, waiting for Jonathan.
- Hub tiers. The consolidated document describes four tiers. CONCEPT.md has three tiers plus a PCIe card, with Tier 1 split into connection and bridge hubs. The specs follow CONCEPT.md.
- Cost figures. The consolidated document warns that all costs are unchecked estimates. The specs will not quote costs.

## Technical corrections in the older material the specs should keep

- The switch chip with three Gigabit ports and PTP is the KSZ9563. The KSZ8563 is, to the document's knowledge, a 10/100 part. Check before use.
- The KSZ9563 is store and forward, not cut through. Per-hop delay must be budgeted and measured.
- A bypass relay keeps the chain connected, but Gigabit links renegotiate and can be interrupted for up to seconds. It also breaks power pass-through.
- Long USB-C cables are often active and will not pass RS-485. If USB-C shaped connectors are ever used, sell own passive cables and avoid USB branding.
- PoE pass-through along a chain needs power-sourcing circuitry in every module or another power path. This is the same issue as D-201.
- Prototyping: use a Raspberry Pi 5 or Compute Module 4 or 5 for hardware PTP timestamps, not a Pi 4.
- Wireless control: Thread is unsuitable for real-time faders. Bluetooth LE first, then a custom 2.4 GHz link.
- VST3 has been MIT licensed since version 3.8.
- Video streams are 50 to 100 megabits per second, not gigabits.
- Prototype steps for the control surface: read one control on a Raspberry Pi Pico, two Picos with RS-485 transceivers, a master polling knob values, then the discovery cascade with three or more nodes.

## Open questions the older document lists that are still open

- Power distribution along AV chains and joined blocks (D-201).
- Validating the RJ45 bridge plug on a full 12-module row.
- Whether native audio streams are AES67 compatible.
- Which module types use a microcontroller and which use embedded Linux.
- Control surface grid unit, fader length, backplate and latch.
- Inter-aggregator design for small systems versus large consoles.

Each of these is carried into the register or the part file it belongs to.
