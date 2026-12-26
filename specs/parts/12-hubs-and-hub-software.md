# 12 Hubs and hub software

Status: draft. Open: Q-029, Q-030.

## Requirements

Tiers

- 12-R01 Tier 1, connection and bridge hubs, shall do routing and level only. The USB version shall appear as a class-compliant USB audio device with no driver. Other versions bridge to Dante, AES50 and AVB.
- 12-R02 Tier 2, the simple hub, about two modules wide, shall have modest processing and no feature limits, only limits on processing power.
- 12-R03 Tier 3, the large hub, six to eight modules wide, shall replace a DSP processor or high-channel mixer, with some video processing and a 10 Gigabit port.
- 12-R04 A PCIe card shall let any capable computer act as a hub, with network ports including 10 and 40 Gigabit and hardware timing.
- 12-R05 One common networking design shall serve every hub tier and the card, so one driver serves all.
- 12-R06 Several hubs shall be able to work together (Q-029).

Software

- 12-R10 The hub shall run a real-time Linux operating system tuned for audio and video, similar in approach to Elk Audio OS (Q-030).
- 12-R11 Audio processing shall be plugins. VST3 shall be supported, with LV2 and CLAP desirable. A default set shall include EQ, compression, gate, reverb and delay.
- 12-R12 Automatic gain setting, automatic microphone mixing, echo cancellation and noise reduction shall be offered.
- 12-R13 Video processing shall include colour balance, chroma key, overlays, switching and streaming, built on libraries such as libobs.
- 12-R14 A resource dashboard shall show processor, memory and network load. Users may run anything their hardware can handle.
- 12-R15 A view shall show all modules, their physical order and status.
- 12-R16 The hub shall send shell, Telnet and SSH commands to third-party equipment.
- 12-R17 A Matter bridge and Home Assistant integration shall be offered.
- 12-R18 Virtual sound card and camera drivers shall let computers use system audio and video as ordinary devices.
- 12-R19 Software that carries media shall not claim to carry audio in Switchboard, which does not carry audio.

## Accessibility

- Hub web interface shall conform to part 00 and be fully operable by screen reader.

## Failure behaviour

- A plugin that crashes shall be isolated, the channel bypassed, and the fault spoken.

# Detailed requirements (depth pass, 26 December 2026)

## Capacity targets (default, to be confirmed by prototypes)

- 12-R30 Tier 1 hub: up to 32 channels of routing and level between ports, no plugins.
- 12-R31 Tier 2 hub: up to 64 channels in and out, up to 64 plugin instances at 48 kHz and 1 ms buffer, 1 video stream in and out.
- 12-R32 Tier 3 hub: up to 256 channels, 256 plugin instances at 48 kHz, 8 video streams, one 10 Gigabit port.
- 12-R33 A PCIe card system shall scale with the host computer and shall be limited only by its processor and memory.
- 12-R34 Each tier shall publish measured, not promised, channel and plugin numbers.

## Real-time processing

- 12-R40 The audio engine shall run in fixed blocks of 32, 64 or 128 samples, chosen by the user, with latency shown in milliseconds for each.
- 12-R41 The audio thread shall never wait for memory allocation, file access or network. Plugins shall run in separate processes where practical so a crash bypasses only that plugin (11 failure behaviour).
- 12-R42 The engine shall report processor load per plugin and per channel, and shall refuse a change that would push load over 90 percent, with a spoken reason.
- 12-R43 Plugins shall be VST3. LV2 and CLAP are desirable. Each plugin shall report parameters with names and ranges so that mapping and speech work (part 04).
- 12-R44 Any plugin parameter shall be mappable to a control and shall be spoken by name and value.

## Default processing set

- 12-R50 Equaliser (parametric, up to 8 bands, shelves, high and low pass), compressor, gate, limiter, delay up to 2 seconds, reverb, de-esser, and a feedback suppressor. Each shall be open source or the project's own.
- 12-R51 Automatic gain setting: measure a channel for 10 seconds and set trim to a target, with spoken result.
- 12-R52 Automatic mic mixing: gain sharing with a maximum number of open mics, and a manual override.
- 12-R53 Echo cancellation and noise reduction: for conferencing use, with a measurement of added latency.

## Video

- 12-R60 The video engine shall build on existing open-source libraries such as libobs.
- 12-R61 It shall offer scenes, switching, colour balance, chroma key and overlays, each operable by keyboard and speech.
- 12-R62 It shall encode for streaming once, with a distribution codec, after leaving the intra-frame codec of part 08.
- 12-R63 It shall support video conferencing applications on the hub where the processor allows, with virtual camera and virtual sound card drivers on the computers on the network.

## System services

- 12-R70 The hub shall serve the web interface of part 09 and the configuration of part 04.
- 12-R71 The hub shall hold the master configuration, the snapshots, the log and the module list, and back them up on demand to a file and to a connected storage device.
- 12-R72 The hub shall run the Matter bridge and Home Assistant integration (12-R17) as separate services that can be switched off.
- 12-R73 The hub shall send shell, Telnet and SSH commands to third-party equipment under the mapping of part 04.
- 12-R74 Multiple hubs: one primary and followers (Q-029). Followers shall mirror configuration and take over within 10 seconds on primary loss.

## Updates and operating system

- 12-R80 Updates shall be signed, atomic and roll back (as 07-R51). The operating system shall be read-only with an overlay.
- 12-R81 The operating system shall be a real-time Linux (Q-030) with patches or a similar approach to Elk Audio OS, and its source and build scripts shall be public.

## Accessibility

- 12-R90 First-run setup shall be possible with a screen reader alone, through the hub's own web page or the USB-C serial, and shall not need a display.
- 12-R91 Every dashboard figure shall have a text equivalent. No chart shall be the only way to see a value.

## Tests

- Plugin load runs at each tier. A 48-hour soak test. Hub switchover. Screen reader first-run walkthrough. Interop with Zoom and Teams.

## Open items

- Q-029, Q-030.
