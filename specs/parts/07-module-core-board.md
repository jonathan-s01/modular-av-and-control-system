# 07 Module core board

Status: detailed draft (the detailed section is at the end of this file). Open: Q-020 to Q-022.

## Requirements

- 07-R01 Every module shall use a shared core: switch, processor, power, timing and status.
- 07-R02 The switch shall be a managed Ethernet switch with at least 3 Gigabit ports and hardware PTP timestamping. The KSZ9563 is the reference part. The KSZ8563 is believed to be 10/100 and shall not be used for Gigabit (Q-020).
- 07-R03 The switch is store and forward. Per-hop delay shall be budgeted and measured, not assumed.
- 07-R04 Simple modules may use a microcontroller. Modules with heavier work shall use an embedded Linux processor (Q-021).
- 07-R05 Standard modules shall be sealed with an integrated or factory-fitted core board.
- 07-R06 A premium host shell module shall open with tools to take a personality board. The interface shall be digital only: I2S or TDM audio, I2C or SPI control, plus bulk power such as 5 V and 48 V. Each personality board makes its own clean analogue power. Boards are swapped with power off.
- 07-R07 Blank core boards and blank module enclosures shall be sold.
- 07-R08 Common modules shall be offered in 1, 2, 4 and 8 channel versions and in several quality tiers.
- 07-R09 Secure boot and signed firmware shall be used. A change that makes the module unresponsive shall roll back to the last known good configuration.
- 07-R10 For prototypes needing hardware PTP, use a Raspberry Pi 5 or Compute Module 4 or 5.

## Failure behaviour

- Watchdog reset keeps the switch forwarding where the hardware allows.

## Alternatives not chosen

- Different core boards per module family.

# Detailed requirements (depth pass, 26 December 2026)

## Blocks on the core board

- 07-R20 The core board shall hold: a 3-port Gigabit switch with PTP, a processor, power conversion, a clock, a status LED driver, a watchdog, and a header to the I/O section.
- 07-R21 Port 1 and port 2 shall go to the side jacks through magnetics. Port 3 shall be internal to the processor through RGMII or an equivalent.
- 07-R22 The switch shall support 802.1Q VLANs, strict priority queues, IGMP snooping, RSTP and hardware PTP timestamping on the external ports.
- 07-R23 The clock shall be a temperature-compensated crystal oscillator with at most plus or minus 2.5 ppm for standard modules. A higher tier shall use a better oscillator, discipline it from PTP, and may offer word clock out.
- 07-R24 Audio shall move between processor and converters over I2S or TDM at 48, 96 or 192 kHz, with a shared master clock derived from the PTP clock.
- 07-R25 The status LED driver shall give RGB at 8 bits per channel, set by the processor and, in fault, by the watchdog.
- 07-R26 The watchdog shall be a separate microcontroller on bypass and ultra-reliable versions, and may be a processor feature on standard modules.

## Processor classes

- 07-R30 Class M (microcontroller, for example a Cortex-M7 or similar class, under 1 W): relay, GPIO, DMX, MIDI, RS-232, IR, simple audio modules up to 8 channels at 48 kHz.
- 07-R31 Class L (embedded Linux system on chip, 1 to 5 W): USB host, media, Bluetooth, video encode, multi-channel audio over 8 channels, and any module running plugins.
- 07-R32 A module shall declare its class in its descriptor. The hub shall treat class M modules as having fixed features and class L as upgradable.
- 07-R33 Class L modules shall run a minimal read-only root with an overlay, so power loss never corrupts the system.

## Personality board interface (premium host shell)

- 07-R40 The interface shall carry: I2S or TDM audio in and out, up to 16 channels in each direction at 48 kHz and 8 at 192 kHz; I2C or SPI control; a reset line; an interrupt; ground; and bulk power rails at 5 V and 48 V.
- 07-R41 The connector shall be keyed, locking, and rated for at least 100 insertions. The choice of connector is open (Q-022).
- 07-R42 A personality board shall carry an EEPROM with its identity, so the core can configure itself. The EEPROM shall hold type code, serial number, calibration data and a signed manifest.
- 07-R43 The core shall refuse a personality board with a bad manifest and shall speak or show why.
- 07-R44 Power shall be removed before a board is changed. A cover interlock shall remove power when the cover opens, so a swap is safe.

## Firmware

- 07-R50 Firmware shall be updated through the hub or the module web page. Updates shall be signed and carry a version number. A downgrade needs the admin's confirmation.
- 07-R51 There shall be two firmware slots. A new image shall boot once on trial and the old image shall return if the new one does not confirm within 60 seconds.
- 07-R52 Configuration shall be stored separately from firmware, with a version number, and shall roll back with the last known good.
- 07-R53 Every module shall keep a log of the last 200 events across power cycles.

## Security

- 07-R60 Secure boot shall verify the bootloader and the firmware with keys held by the project. A premium host shell may allow a user key if the owner sets it, with a visible warning.
- 07-R61 Network services shall be off until enabled. SSH shall need keys, never passwords alone.
- 07-R62 Each module shall have a unique identity certificate for hub-to-module trust.

## Tests

- Boot and rollback after a power cut at every point of an update. Switch behaviour with 12 hops and full load. Personality board swap with 100 cycles.

## Open items

- Q-020, Q-021, Q-022.
