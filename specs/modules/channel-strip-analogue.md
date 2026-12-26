# Analogue channel strip

Status: outline, nothing built. Group: Audio inputs.

## Summary

- Channel or port options: 1, 2.
- Connectors: XLR in, XLR out.
- Processor class: M (microcontroller) (07-R30, 07-R31).
- Typical power draw in watts: 10 (default, to be measured).

## Requirements specific to this module

- MOD-channel-strip-analogue-R01 Real analogue equaliser and compressor under digital control, with recall of every setting.
- MOD-channel-strip-analogue-R02 Digital control shall be reachable by touch-identify and speech.

## Common requirements

- Mechanical: module form factor and joining as part 06.
- Power: the stated typical draw shall be reported to the hub once per second (10-R23).
- Network, timing and streams as parts 08 and 09. Control by OSC and AES70.
- Identification: the LED states of 06-R93, each also spoken or written by software, and identify by flashing.
- Firmware updates: signed, with trial boot and rollback (07-R50, 07-R51).
- Faults: reported by position as part 11, and never by light alone.
- Accessibility: every setting is reachable by the web interface with a screen reader and by mapped controls. Names describe function, never a printed label or a look.

## Quality tiers

- Offered in several tiers (07-R08). Tier names and measured figures are set when prototypes exist. Specifications for each tier shall be measured, not promised.

## Tests

- Audio or signal measurements against the module's targets, a 24-hour soak, a pull-the-plug test, and a screen reader walkthrough of its web page.
