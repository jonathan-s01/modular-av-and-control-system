# 08 Network and timing

Status: detailed draft (the detailed section is at the end of this file). Depends on D-003, D-004, D-204. Open: Q-023, Q-024, Q-037 to Q-039.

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

# Detailed requirements (depth pass, 26 December 2026)

## Bandwidth reference (computed, uncompressed audio payload only)

- One audio channel at 48 kHz and 24 bit is 1.152 megabits per second. At 96 kHz it is 2.304. At 192 kHz and 32 bit it is 6.144.
- With RTP, IP and Ethernet headers at 1 ms packets, add about 15 percent. A 64-channel 48 kHz stream set costs about 85 megabits per second.
- A 1 Gigabit link therefore carries over 700 channels at 48 kHz and 24 bit, or about 140 at 192 kHz and 32 bit, before video. Video streams at 50 to 150 megabits per second each take most of the rest.
- 08-R40 The hub shall compute the planned load on every link from the routing table and refuse a route that would pass 80 percent of any link, with a spoken reason. It shall warn at 70 percent (08-R03).
- 08-R41 The first link of a chain carries all chain traffic, so the hub shall plan an open chain on its single first link. For a closed ring it shall also plan for the case where one link fails and all traffic uses one side.

## Packet and stream rules

- 08-R50 Audio packets shall carry 1 ms of audio by default (48 samples per channel at 48 kHz), and 125 microseconds as an option for low latency on 10 Gigabit.
- 08-R51 Streams shall be multicast UDP with RTP, with payload type L24 (24-bit) as the baseline. L16 may be offered. Any 32-bit format is our own extension (D-206, proposal) and shall be marked as such in the SDP. The stream description shall be offered by SDP, as AES67 requires.
- 08-R52 Playout delay shall default to 1 ms plus 125 microseconds per hop. The hub shall display total latency for every route and shall allow a per-route override.
- 08-R53 DSCP values shall be: PTP event messages EF (46), audio EF (46) at the audio priority queue, video AF41 (34), control CS4 (32), lighting AF31 (26), best effort 0.
- 08-R54 VLANs by default: 10 for real-time media, 20 for control, 30 for general computer traffic, and 99 for management. The hub shall assign them and users shall not need to touch them.

## Timing

- 08-R60 PTP shall use the IEEE 1588-2019 default profile at first, with the AES67 media profile selectable. Domain number 0 by default. Sync interval 125 ms, announce interval 1 s.
- 08-R61 Every module shall report its offset from the master to the hub every second. The hub shall alert when any offset passes 1 microsecond for 3 seconds.
- 08-R62 The best master shall default to the hub, and shall fall back to the highest-quality module clock, then to any module.
- 08-R63 A transparent clock shall add the residence time of each hop to the correction field. Where a switch is store and forward the residence time shall still be measured, not assumed (07-R03).
- 08-R64 Audio output shall not play until PTP lock is held for 2 seconds after start or after master change, and the module shall hold last sample or mute during loss, as part 11 says.

## Redundancy and rings

- 08-R70 RSTP shall run on ring links only. Convergence shall be under 1 second (default). Streams may drop during convergence, and the hub shall report the event.
- 08-R71 Loops made by wrong cabling shall be detected by RSTP and a link blocked, with a spoken message naming the two modules.
- 08-R72 No module shall forward packets from the control VLAN onto the general VLAN, nor from any VLAN to another.

## Configuration of third-party switches

- 08-R80 The hub shall configure only switches on a published list, and shall show a preview of changes before applying them. The list shall give model, firmware, and tested features.
- 08-R81 If a switch is not on the list, the hub shall explain in plain words what the switch must support: VLANs, strict priority queues, IGMP snooping and PTP transparent clock.

## Video

- 08-R90 Video inside the network shall be sent as RTP with a low-latency intra-frame codec. Candidate: JPEG XS, with motion JPEG as fallback (Q-024). Target end-to-end delay under 2 frames.
- 08-R91 A video route shall show its bandwidth. Default 100 megabits per second for 1080p60, 200 for 4K30 (to be measured).
- 08-R92 Audio embedded in video shall be extracted and sent as AES67 streams so audio never depends on video decoding.

## AES67 coverage (D-204)

Jonathan accepted AES67 compatibility on four requirements. For each: what AES67 itself covers, what our design must add, and how it behaves on ordinary switches.

- 08-R100 Open. AES67 is a published AES standard built from open parts (IEEE 1588 PTP, RTP, SDP). Our design adds nothing closed: every extension (08-R101 to R104) shall be published under the repository licences, and a module shall still work with plain AES67 devices if every extension is switched off.
- 08-R101 Chain and star. AES67 covers this: it runs on IP, so the layout does not matter. Our design adds the first-link bandwidth plan (08-R41), per-hop playout delay (08-R52) and ring handling (08-R70). AES67 says nothing about chains or rings.
- 08-R102 Regular switches. AES67 covers this partly: it expects ordinary managed switches with priority queues and IGMP snooping, and says PTP works best with boundary or transparent clocks, but does not require them. Without PTP support in a switch, PTP messages are delayed unevenly by other traffic, so accuracy falls from about 1 microsecond to tens of microseconds, or worse on a busy link. Audio still works if buffers are larger. Our design adds: the hub measures path delay variation, detects a switch that gives no PTP help, tells the user in plain words, and raises playout delay to a safe default (4 ms, Q-039). Without IGMP snooping a switch floods multicast to every port, so the hub warns when a planned load would be flooded. Small networks only are claimed for this case.
- 08-R103 Timing of the daisy chain. AES67 covers a clock source, PTP, and its media profile (125 ms sync interval, 1 s announce), a mandatory 48 kHz rate with 44.1 and 96 kHz optional, and 1 ms packets. It does not require per-hop correction in a chain of twelve switches. Our design adds: transparent clock in every module (08-R63), offset per hop reported to the hub (08-R61), best-master choice and failover (08-R62), mute on lost lock (08-R64), PTP-aligned transmit windows (08-R33) and the lock-hold rule.
- 08-R104 Beyond AES67. Rates above 96 kHz and any 32-bit stream (D-206, proposal) may fall outside what other AES67 devices accept. Our modules shall use only the AES67 baseline (48 kHz, 24 bit, 1 ms packets) when sending to a device that does not advertise more in its SDP.

## Accessibility

- Every network fault is spoken in plain words with the module position, never a technical code alone.

## Tests

- Two-node PTP audio first, then 6, then 12 hops, measuring offset, jitter and added latency.
- Fail a ring link and measure convergence.
- Load a link to 90 percent and verify the hub refuses the route.
- Verify interop with an AES67 device and with Dante in AES67 mode.

## Open items

- Q-023, Q-024, Q-037, Q-038, Q-039.
- D-206 (proposal): 32-bit float between our own modules. Not assumed.
