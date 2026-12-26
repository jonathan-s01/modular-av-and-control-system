# 11 Reliability

Status: detailed draft (the detailed section is at the end of this file).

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

# Detailed requirements (depth pass, 26 December 2026)

## Layers of protection

- 11-R20 Level 0, standard module: alive messages, rings, fast fault reports, rollback.
- 11-R21 Level 1, bypass module: level 0 plus a watchdog and a relay that joins the two network ports on failure.
- 11-R22 Level 2, ultra-reliable module: duplicated processing and network, two chains, hub selects the healthy stream.
- 11-R23 Each module sheet shall state its level. A system plan in the hub shall show the level of every path.

## Alive messages and fault detection

- 11-R30 Every module shall send an alive message to the hub every 1 second (default), with a counter, uptime, temperature, supply voltage and a health byte.
- 11-R31 The hub shall treat a module as late after 2 missed messages and as lost after 3.
- 11-R32 If an active stream stops, the hub shall query the module within 100 ms. A reply means a software fault in that stream. No reply and a live neighbour means a dead module or link. No reply from neighbours either means the fault is nearer the hub.
- 11-R33 The hub shall report the result by position and in plain words, for example "Microphone input 2, position 5 in chain A, is not answering. Positions 4 and 6 are fine."
- 11-R34 Reports shall go to speech, to the web page, to a log, and to a configured output such as a relay or a message, and never rely on a light alone.
- 11-R35 A report shall repeat only as often as is useful (default at start, after 1 minute, then every 10 minutes while the fault stays) and shall have a one-step acknowledge.

## Bypass relay version

- 11-R40 The watchdog shall monitor the processor heartbeat (default 100 ms), the supply rails, and temperature. Any failure for 500 ms shall drop the relay to bypass.
- 11-R41 The relay shall be fail-safe: de-energized, it connects the two ports (bypass). A latching relay does not do this on its own, because it keeps its state when power is lost, so a latching relay may be used only with a stored-energy circuit that drives it to bypass when power fails, and the sheet shall say how that was tested.
- 11-R42 In bypass, the two external ports shall connect through a path that preserves Gigabit signals (relay and magnetics must be rated for Gigabit).
- 11-R43 Bypass shall break power pass-through for the module. Downstream modules shall have their own power or the hub shall warn.
- 11-R44 Gigabit links renegotiate when bypass switches, and traffic may stop for up to a few seconds. The hub shall report it and shall re-establish streams.

## Ultra-reliable version

- 11-R50 Two independent processors and switches, each on its own chain, shall send the same stream with sequence numbers.
- 11-R51 The receiver shall use stream redundancy (as in SMPTE ST 2022-7) to pick packets from either chain with no interruption.
- 11-R52 The hub shall report the loss of either path, even though audio continues unbroken.
- 11-R53 A separate splitter device may offer the same for an existing module, using a switch with seamless redundancy.

## Recovery

- 11-R60 A module that loses power shall return to the last known good configuration and shall not move motorised faders or unmute outputs until the hub confirms.
- 11-R61 Outputs shall fade out over 20 ms on loss of the stream and shall not produce a pop or a burst of noise.
- 11-R62 The hub shall restore routes and gains within 10 seconds of a module rejoining.

## Environmental limits

- 11-R70 Modules shall report temperature and shall derate at 70 degrees C and shut down at 85 degrees C (defaults), with a spoken warning at 65.

## Reporting targets

- 11-R80 Reliability targets are open (Q-028). Until then the spec records measured results of prototypes, never claims.

## Tests

- Pull each cable, unplug each module, kill each process, short each output. Measure detection time, report time and recovery time. Repeat 100 times for the bypass relay.
