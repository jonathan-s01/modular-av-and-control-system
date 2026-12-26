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
