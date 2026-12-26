# Open questions

Smaller questions that do not stop the specs. Each has the default the specs assume. Answer any of them and it moves to the decision register. On 26 December 2026 Jonathan had not yet looked at these, so none of the defaults is accepted yet.

Q-001 Control bus speed. Default: 1 megabit per second RS-485, 8 data bits, no parity, 1 stop bit. Part 01.

Q-002 Poll rate. Default: each block polled at least 200 times per second, so a touch is seen within 5 ms plus transit. Part 01.

Q-003 Maximum blocks per column. Default: 16, as in CONCEPT.md. Part 01.

Q-004 Heartbeat. Default: a block counts as stopped after 3 missed polls in a row. Switchboard has no value yet. Part 01.

Q-005 Block address size. Default: 1 byte, with 0 for broadcast and 255 reserved. Part 01.

Q-006 Block serial number. Default: 8 bytes, unique, set at manufacture. Part 01.

Q-007 Control column connector between blocks. Default: RJ45 with a short bridge plug. The pogo-contact and USB-C-shaped alternatives stay as alternatives. Part 01.

Q-008 Pinout of the eight RJ45 wires on the control bus. Default is in part 01. Needs a check against RS-485 and Ethernet-damage cases. The prototype parts list (reports/control-prototype-parts.md) suggested a different pinout. The supply is now 24 V (D-207); new case: plugging a block into a passive power-over-Ethernet port (see 01-R63).

Q-009 Should the control protocol keep MIDI 2.0 Property Exchange as an alternative? Default: no, CBOR only. Part 03.

Q-010 Switchboard heartbeat interval and timeout. Default: from Q-002 and Q-004. Part 03.

Q-011 Slot pitch (was grid unit). Not accepted at 25.4 mm. Working value 32 mm under proposal D-208; 36 mm is the fallback. Part 02.

Q-012 Touch sensitivity and false-touch limits. Default: to be set from prototype tests. Part 02.

Q-013 Channel display size. Settled as D-209 (8 lines of 16 characters).

Q-014 Fader length options. Settled as D-210 (60 mm and 100 mm).

Q-015 Latch or screw fastening between blocks and backplate. Default: screws. Part 02.

Q-016 Inter-aggregator design for small systems versus large consoles. Default: raw Layer 2 frames as in CONCEPT.md. Part 03.

Q-017 Microcontroller in each block. Default for the bench prototype: Raspberry Pi Pico 2 with a separate touch sensor chip. The alternative is a chip with built-in touch sensing, such as an ESP32-S3, which costs more per block. Part 02.

Q-018 Version numbering for the mapping file format. Default: a version number in the first line, whole numbers. Part 04.

Q-019 Wireless link latency target. Default: under 10 ms at the 99th percentile. Part 05.

Q-020 Reference switch chip. Default: KSZ9563 family, checked against the data sheet before use. Part 07.

Q-021 Which modules use a microcontroller and which use embedded Linux. Default: microcontroller for relay, GPIO, simple I/O; Linux for hubs, USB host, media, video and processing modules. Part 07.

Q-022 Core board connector between core and personality boards. Default: undecided, to follow prototyping. Part 07.

Q-023 PTP accuracy target. Default: under 1 microsecond across 12 hops. Part 08.

Q-024 Video intra-frame codec. Default: JPEG XS as the first candidate, an alternative is motion JPEG. Part 08.

Q-025 Machine-readable list of OSC addresses and AES70 objects. Default: JSON, published in the repo. Part 09.

Q-026 Which electrical safety certifications to target first for the outlet module. Default: those for Canada and the United States. Part 10.

Q-027 Safe contact voltage limit. Default: at or below 60 V DC. Part 10.

Q-028 Reliability targets, such as hours between failures. Default: none until prototypes exist. Part 11.

Q-029 How several hubs share work and configuration. Default: one primary hub, others as followers. Part 12.

Q-030 Hub operating system and processor. Default: a Linux-class processor, with an Elk-style real-time kernel. Part 12.

Q-031 In-wall mounting: chassis or slim wall plate first. Default: in-wall chassis. Part 06.

Q-032 Battery chemistry. Default: lithium iron phosphate. Part 10.

Q-033 Ethernet type for aggregator links. Default: a local experimental type until one is registered. Part 03.

Q-034 Default OSC ports. Default: 8000 UDP and 8001 TCP. Part 09.

Q-035 Braille display protocols to support first. Default: USB HID braille and BRLTTY. Part 05.

Q-036 Large amplifier modules (over 300 W): built-in mains supply or several auxiliary modules. Default: built-in mains supply. Part 10.

Q-037 Bit depth beyond 24 bit on the network. Default: 24 bit integer on the network (AES67 L24), 32-bit float inside the hub. See D-206. Part 08.

Q-038 Check the DSCP values of 08-R53 against the published AES67 recommendation before they are fixed. Default: the values in 08-R53. Part 08.

Q-039 Behaviour on switches without PTP support: default playout delay and the wording of the warning. Default: 4 ms playout delay and a plain-words warning. Part 08.

Q-040 Largest base size. Default: up to 8 by 4 slots. Jonathan wants at least that. Part 02.

Q-041 Small switches for four buttons in one slot (2 by 2). Full-size keyboard switches need about 19 mm each and do not fit. Default: low-profile mechanical or tactile switches on about 15 mm pitch, to be found. Part 02.

Q-042 How a base is removed from a packed panel when bridge plugs join it to its neighbours. Default: a retractable bridge plug released from the front. Part 02.

Q-043 Whether a 1.3 inch square display fits a slot. Default: yes at 32 mm, only if the panel outline is under about 31 mm. Part 02.
