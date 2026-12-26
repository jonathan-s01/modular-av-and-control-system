# 08 Network and timing

Status: draft. Depends on D-003, D-004. Open: Q-023, Q-024.

## Requirements

Links

- 08-R01 Gigabit Ethernet shall be the baseline. A 10 Gigabit tier shall serve video and dense modules.
- 08-R02 Chains shall be short branches from a hub. Either end may return to the hub to form a ring protected by RSTP.
- 08-R03 Each chain shall have a stated bandwidth budget. At Gigabit speed, the first link carries all traffic of the chain, so the hub shall warn when planned streams exceed 70 percent of the link.

Timing

- 08-R10 Clocks shall use PTP (IEEE 1588), with each module's switch acting as a transparent clock where supported.
- 08-R11 The system shall measure and show the accuracy per hop. Target: 1 microsecond across 12 hops (Q-023).

Media

- 08-R20 Audio and video shall travel as RTP over UDP. Native audio shall be AES67 compatible wherever practical, to work with AES67, Dante in AES67 mode, and RAVENNA.
- 08-R21 Lighting shall use sACN or Art-Net.
- 08-R22 Video inside the network shall use a light intra-frame codec at tens to about 150 megabits per second per stream. Streaming re-encodes once more. The codec choice is open (Q-024).

Traffic

- 08-R30 Quality of service shall be strict priority: PTP first, then audio, video, lighting and control, then general traffic.
- 08-R31 VLANs shall separate real-time media, control and general traffic.
- 08-R32 Multicast with IGMP snooping shall stop a stream at the last interested module.
- 08-R33 The hub may assign each module PTP-aligned transmit windows. Where 802.1Qbv exists it shall be hardware enforced.
- 08-R34 The hub shall configure supported off-the-shelf managed switches for VLANs, QoS, PTP and IGMP, from a published list.

## Failure behaviour

- Loss of the PTP master selects a new one by best-master selection, and the hub announces the change. Audio streams mute rather than glitch if timing is lost for over 100 ms.

## How it will be tested

- Two-node PTP audio first (as in the development path), then 12 hops.
