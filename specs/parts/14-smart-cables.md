# 14 Endpoint smart cables

Status: draft.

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
