# 01 Control column bus

Status: detailed draft. Values marked default come from registers/open-questions.md and may change. Depends on D-001, D-006, D-007, D-008. Does not depend on D-201.

## Purpose

Defines how the blocks in one control column talk to the column controller, called the aggregator. Covers the electrical bus, polling, address discovery, the connector, and the safety rule.

## Terms

- Block: one control unit on the column.
- Aggregator: the controller at the start of a column. It owns the bus.
- Column: a line of bases (blocks) in physical order. One base is one bus address, however many slots and tops it has (02-R105). The most bases per column is set by addressing and power, not by a fixed 16 (Jonathan expects 16 to 20 per row).
- Poll: a request from the aggregator to one block.
- Enable line: a dedicated wire that tells a block it may take part.

## Requirements

Electrical

- 01-R01 The bus shall be RS-485, half duplex, one differential pair.
- 01-R02 The default speed shall be 1 megabit per second, 8 data bits, no parity, 1 stop bit.
- 01-R03 Only the aggregator may start a transmission. A block shall transmit only in direct reply to a poll addressed to it.
- 01-R04 The bus shall have one termination of 120 ohms at the aggregator end and one at the far end. The last block shall switch its own termination on when its enable-out line sees no further block.
- 01-R05 Blocks shall have 3.3 V or 5 V logic isolated from the data pair by an RS-485 transceiver rated for at least 12 V common mode.

Polling

- 01-R10 The aggregator shall poll every known block in turn, at least 200 full rounds per second.
- 01-R11 A poll reply shall carry: control changes since the last poll, touch states, and a one-byte health value.
- 01-R12 A block that sends nothing for 3 polls in a row shall be marked stopped. The aggregator shall report it by its physical position, with the blocks on either side.
- 01-R13 A block marked stopped shall be polled slowly (once per second) so it can rejoin on its own.
- 01-R14 A reply shall never be longer than 64 bytes, and in a normal poll round it shall be 24 bytes or fewer, request and reply together, so that 16 blocks complete a round in under 5 ms at 1 megabit per second (about 10 microseconds per byte plus 50 microseconds turnaround per block). Larger data (display text, firmware) shall use separate numbered messages sent in extra slots between rounds, never inside a round.

Discovery cascade

- 01-R20 At start, the aggregator shall enable only the first block through the enable line. All others stay silent.
- 01-R21 The enabled block shall report its 8-byte serial number and its block type. The aggregator shall give it a 1-byte address, starting at 1, then tell it to pass the enable signal on.
- 01-R22 The cascade shall continue until no block answers within 20 ms. The order of addresses is the physical order of the blocks.
- 01-R23 Address 0 is broadcast, 255 is reserved. A block with no address shall ignore every message except a discovery message.
- 01-R24 The aggregator shall store the serial numbers and order. After a power cycle, it shall run the cascade again and compare. A changed order, a missing block or a new block shall be reported in speech and text.
- 01-R25 If the same serial number is seen twice, the aggregator shall refuse both and report a duplicate.

Multi-width blocks

- 01-R30 A base more than one slot wide shall carry one control board and shall pass the neighbouring column's bus through behind it without connecting it.

Connector and wiring

- 01-R40 Adjacent blocks shall be joined by RJ45 and a short bridge plug, or by an Ethernet cable.
- 01-R41 The default pinout of the eight RJ45 wires is: pins 1 and 2 data pair (RS-485 A and B), pin 3 enable line, pin 6 signal ground, pins 4 and 5 positive supply, and pins 7 and 8 supply return. Each pin is rated about 1.5 A, so a connector carries at most 3 A. No separate status line exists in this pinout.
- 01-R42 The control pinout shall never be the same as a live Ethernet pinout. A block shall never apply voltage to a pin until 01-R50 is satisfied.

Safety rule

- 01-R50 On connection, a block shall apply no power and enable no driver. It shall first listen for a valid system hello on the data pair at a low, safe level.
- 01-R51 Only after a valid hello shall the aggregator raise the supply on pins 4 and 5.
- 01-R52 If a computer or Ethernet switch is plugged in, no valid hello is seen and nothing is powered. This shall be tested as a requirement, not left as an assumption.
- 01-R53 All data pins shall tolerate a connection to a live Ethernet port, including 48 V power over Ethernet, without damage. This shall be tested.

Power

- 01-R60 A column shall be fed from the aggregator at a nominal 24 V (D-207). The first connector carries the current of the whole column, so a column shall not draw more than 3 A, which is 72 W. The planner shall count the draw per top and per base (02-R120 to R124) and check it before anything is added. A column that needs more shall be fed from both ends or in the middle through a power insert block. The aggregator shall be rated for 3 A, not 4 A. The 3 A limit applies to each column connector alone: a unit that starts several columns is limited by its own supply input (D-205).
- 01-R61 The aggregator shall report supply voltage and total current in the column. A block shall report if its own voltage falls below 9 V.
- 01-R62 On overload, the aggregator shall switch off the column supply and report it plainly: the position of the first block that drew too much if it can tell.
- 01-R63 Because the supply pins (4 and 5, with return 7 and 8) match the pins that passive 24 V power-over-Ethernet uses, every block and aggregator shall survive 57 V on any pin pair, indefinitely, without damage. It shall detect voltage arriving on its supply pins before it enables its own output, and shall report it plainly.

Colour and indicators

- 01-R70 Each block shall have a light that shows its state, and each state shall also be spoken or written by the host. No state shall be shown by colour alone.

## Interfaces to other parts

- Part 02: block types, controls and touch sensors report through the poll reply.
- Part 03: the aggregator talks to the main controller. Switchboard has a draft of this link in sb-hardware: descriptor in physical order, CBOR frames. Still to do on the software side: USB serial transport, following blocks added or removed while connected, and speaking block faults.
- Part 08: aggregators may link to each other by raw Layer 2 frames. That link is out of scope here and is described in part 03.

## Accessibility requirements

- Every fault in this part shall be spoken by position, for example "Column 1, block 2 stopped responding, between block 1 and block 3".
- The first-time discovery shall announce each block as it joins.

## Failure behaviour

- Bus short or noise: the aggregator shall stop the column, report and retry after 5 seconds, up to 3 times, then wait for a person.
- Block lost in the middle: blocks after it stay enabled only if the enable line still reaches them; otherwise they are reported as unreachable, not as failed.
- Aggregator reset: blocks shall keep their last values and shall not move motorised faders until polled again.

## How it will be tested

- Bench: a two-block rig with a logic analyzer for 01-R03, R10, R20 to R25.
- Fault injection: unplug blocks, short the pair, plug in a laptop and a PoE switch (R50 to R53).
- Software side: Switchboard's simulated device already covers the host half of 01-R12 and R24.

## Open items

- Q-001 to Q-008.
- D-104 is settled: RJ45. Proposal D-207 (24 V supply) and open item D-205 (starter units with several columns) are not yet decided.
- D-201 does not affect this part, but the shared power rail may later move onto this connector's supply pins.

## Alternatives not chosen

- Magnetic spring-pin contacts between adjacent blocks, with RJ45 only where a cable is needed.
- USB-C shaped connectors that do not carry USB.
- Contacts through the backplate.
