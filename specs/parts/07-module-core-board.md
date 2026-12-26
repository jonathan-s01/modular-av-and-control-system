# 07 Module core board

Status: draft. Open: Q-020 to Q-022.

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
