# 14 Endpoint smart cables

Status: detailed draft (the detailed section is at the end of this file).

## Requirements

- 14-R01 A smart cable shall be a small inline unit with an RJ45 jack at one end and an XLR, quarter-inch or headphone connector at the other, containing a preamplifier or headphone amplifier, converter, processor and PoE power.
- 14-R02 It shall attach to the microphone or instrument through a short replaceable jumper, so strain never reaches the instrument connector. The release latch shall be recessed so the jumper is meant to stay attached.
- 14-R03 Versions shall include microphone input, instrument input acting as an active DI, and a personal in-ear monitor output with a volume control.
- 14-R04 Each cable shall identify itself, so the software lists only connected sources, labels them by type and loads a suitable starting preset.
- 14-R05 Each shall take PoE from a standard switch, with a single Ethernet home run, as a star.
- 14-R06 Later versions may include microphones with the electronics built in and an RJ45 connector, and partner products such as powered speakers with a native network input.
- 14-R07 The volume control shall be usable by touch and shall announce its level.

## Failure behaviour

- On PoE loss the cable shall mute cleanly without a pop.

# Detailed requirements (depth pass, 26 December 2026)

## Mechanical

- 14-R20 The unit shall be about 90 mm long, 25 mm wide and 20 mm tall (default), in a metal case with strain relief at both ends.
- 14-R21 The RJ45 end shall be a standard shielded plug on a short flexible tail of 150 mm, so the unit hangs from the cable, not from the connector.
- 14-R22 The instrument end shall be a female connector (XLR, quarter-inch or headphone) that takes a replaceable jumper cable. The jumper shall be a normal cable with the same connector at both ends.
- 14-R23 The recessed latch shall be released only with a small tool or a key so the jumper stays attached in normal use.
- 14-R24 Units shall be marked by function in raised letters and braille, and the three versions shall be told apart by shape of case.

## Electrical

- 14-R30 Power shall come from PoE at 802.3af, class 1 or 2 (under 6.5 W, default). The unit shall report its class.
- 14-R31 Microphone version: one balanced input with gain from 0 to 60 dB in 1 dB steps (default), phantom power switchable by the host with a spoken confirmation, an input pad of 20 dB, a high pass filter, and an equivalent input noise at or below minus 125 dBu (target, to be measured).
- 14-R32 Instrument version: a high impedance input of at least 1 megohm, gain from minus 10 to 40 dB, a ground lift, and active DI behaviour. It shall have a through output to an amplifier through the unit's own jack.
- 14-R33 In-ear version: a headphone output of at least 100 mW into 32 ohms, a volume control with at least 30 steps, and a limiter that the person cannot disable from the control, only from the hub with a spoken warning.
- 14-R34 Each version shall hold a 24-bit converter at 48 kHz by default and 96 kHz as an option.
- 14-R35 Latency, input to network, shall be under 1 ms. Network to output shall be under 1 ms plus the playout delay.

## Identity and presets

- 14-R40 Each unit shall send its identity on connection: type, serial, firmware version and capability list, over mDNS as in part 09.
- 14-R41 The hub shall show only connected units, shall name them by type ("microphone input 3") until the person renames them, and shall load a starting preset for the type.
- 14-R42 A new unit shall flash its light in the hub's identify mode so a person can find which unit it is by touch and by speech.

## In-ear volume control

- 14-R50 The in-ear version shall have a knob with detents, a capacitive touch ring, and a button that mutes.
- 14-R51 On touch the knob shall speak or sound the level through the headphone itself as a quiet tone and by announcement to the hub, never a change in level.
- 14-R52 The knob range may be limited by the hub, and the limit shall be spoken when reached.

## Failure behaviour

- On loss of network, the in-ear unit shall fade to silence in 20 ms and shall return in 100 ms when the stream comes back, not louder than before.
- On loss of power over Ethernet, the microphone unit shall switch off phantom power safely so that no click reaches the system.

## Tests

- Noise, distortion and frequency response measurements. Drop test of 1 m. 5,000 plug and unplug cycles. Phantom power hot plug tests. Latency measurement with a loopback.

## Later versions

- Microphones with built-in network and partner products such as powered speakers. These get their own sheets once prototypes exist.
