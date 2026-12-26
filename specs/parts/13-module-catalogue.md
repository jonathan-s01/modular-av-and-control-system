# 13 Module catalogue

Status: draft in groups. Each module will get its own sheet under specs/modules/ with connectors, channels, quality tier, power draw, controls, firmware class and test list. Until then this file records what each group shall do.

## Audio inputs

XLR microphone; combination XLR and quarter-inch mic or line; stereo quarter-inch balanced line; stereo line with eighth-inch and quarter-inch; instrument (Hi-Z), with and without a through output; phono with RIAA; wireless receiver working with many wireless microphones; analogue channel strip with analogue EQ and compression under digital control.

## Audio outputs

XLR line; balanced quarter-inch stereo; unbalanced quarter-inch and eighth-inch; headphone in quarter-inch and eighth-inch, with a version having a push-button knob; Class D amplifiers up to about 1000 W with swappable speaker plates and monitoring of temperature, clipping and load; wireless in-ear output; speaker management with crossovers, EQ and limiting.

## Other audio

RCA stereo; S/PDIF coaxial and optical; AES3; MIDI; bridges to Dante, AES50, AES67 and AVB/Milan; intercom with TRRS headset jacks.

## Video

HDMI, SDI, DVI, analogue (component, VGA, S-Video), HDBaseT. Hardware encoder module. Simple media server module.

## Lighting and show control

DMX in and out; Art-Net and sACN gateway; LTC and MIDI timecode; GPIO.

## Control and automation

Relay; motor control for screens and blinds; RS-232; IR; solenoid and actuator driver; control gateway.

## Computer, USB and media

USB computer connection; USB over the network, with an output module that emulates the USB device through USB On-The-Go and the Linux gadget framework so no software is needed; USB host module; Ethernet connection module; media module with USB and SD slots; Bluetooth module for audio and for keyboards and braille displays; Arduino-compatible module; extra processing module.

## Infrastructure

Power-in, auxiliary power, outlet and battery modules (part 10); blank module (passes the chain through, may hold a drawer or shelf); a switch module in the module form factor.

## Requirements for every module sheet

- 13-R01 Name modules by function, never by printed label or look.
- 13-R02 State channel counts in 1, 2, 4 and 8 channel versions where they exist.
- 13-R03 State the highest sample rate and bit depth. The target sample rate and depth need a decision (D-202).
- 13-R04 State every status the LED can show and how software speaks each.
- 13-R05 State the firmware class (microcontroller or Linux).
- 13-R06 State which connector plates fit.
