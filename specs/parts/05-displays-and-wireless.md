# 05 Control surface displays and wireless

Status: detailed draft (the detailed section is at the end of this file).

## Requirements

- 05-R01 Small channel displays shall run on the control bus (part 02).
- 05-R02 Larger displays shall be Android tablets running the hub's web interface in a locked-down app over Ethernet, so TalkBack works. The first versions use certified tablets with grid-sized mounts.
- 05-R03 A later purpose-built panel shall have no battery or camera and shall use wired Ethernet.
- 05-R04 A premium tier shall put displays around controls, behind buttons and on knob tops.
- 05-R05 A wireless transmitter block shall serve one or two columns. The first link shall be Bluetooth LE MIDI. A later custom low-latency 2.4 GHz link shall use AES70 messages.
- 05-R06 Thread shall not carry real-time fader data.
- 05-R07 A wireless link shall pair with the same code process as part 03, and shall announce lost links by speech.
- 05-R08 Round-trip latency on the custom link shall be under 10 ms at a 99th percentile. The target is open (Q-019).

## Accessibility

- A tablet display shall be fully usable with TalkBack and never be the only way to reach a function.

## Failure behaviour

- On wireless loss, controls hold their last value and the host announces the loss.

## Open items

- Tablet model certification list. Display app not built.

## Long-term direction

A surface that is a visual display, a tactile and braille display and a haptic surface at once.

# Detailed requirements (depth pass, 26 December 2026)

## Small displays on the bus

- 05-R20 A channel display shall be driven by text lines from the host, up to 8 lines of 16 characters in normal mode, 4 lines of 8 characters in large mode (02-R68). Text shall be UTF-8 limited to the glyphs the display holds, with a replacement mark for the rest.
- 05-R21 Text updates shall use at most 64 bytes per poll reply or a numbered multi-part message (01-R14) and shall refresh within 100 ms.
- 05-R22 Displays shall have 3 contrast steps and 3 backlight steps, set by the host, and shall never turn off while a touch is active.
- 05-R23 Every display text shall also be available as speech by the host, so a display is never the only place information appears.

## Tablet displays

- 05-R30 The tablet app shall be locked to one URL (the hub web page) and shall not allow other apps, settings or system gestures to be reached accidentally.
- 05-R31 The tablet shall connect by wired Ethernet through a USB-C adapter or a built-in port, and shall be powered from the same cable by PoE where it supports it.
- 05-R32 TalkBack shall work on every element. Touch exploration shall be preserved. The app shall not disable accessibility services.
- 05-R33 A certified tablet list shall name model, Android version, tested date and any known problem. The first list is empty until tested.
- 05-R34 A grid-sized mount shall hold a tablet to the column backplate without covering other blocks, and shall allow removal without tools only with a key.
- 05-R35 The purpose-built panel shall have a minimum 10-inch display, wired Ethernet with PoE, no battery, no camera, no microphone unless a person turns it on, and a hardware switch for any microphone.

## Premium displays

- 05-R40 Premium blocks may place small screens behind buttons, on knob tops and around controls, driven by the hub from the same web content or from preview streams.
- 05-R41 A button screen shall show 64 by 64 pixels at least. A frame rate of at least 10 per second shall be possible for previews.
- 05-R42 Premium screens shall never remove a physical tactile cue. Every premium control shall also have the touch behaviour of part 02.

## Tactile and braille

- 05-R50 The braille block of part 02 shall accept braille text from the host in six or eight dot format, and shall report cursor routing and button presses.
- 05-R51 A braille display block shall also work as a standard braille display with a connected computer, through USB or Bluetooth, using the usual protocols (Q-035).
- 05-R52 A tactile pin display and a haptic surface are long-term directions and have no requirements yet.

## Wireless

- 05-R60 The BLE MIDI link shall pair, bond and reconnect automatically. Latency with one hop shall be under 15 ms at 99th percentile (default).
- 05-R61 The custom 2.4 GHz link shall use a fixed channel plan avoiding common WiFi channels, a frame of at most 1 ms, and acknowledge and retry. Target latency is in Q-019.
- 05-R62 A link shall be encrypted with a key set at pairing. Pairing shall need a physical action on both ends.
- 05-R63 The transmitter block shall report battery and signal strength and shall speak both when asked and at low levels (20 percent and 5 percent).
- 05-R64 Radio parts shall be certified in each market before sale.

## Tests

- TalkBack walkthrough of the tablet app. Braille display compatibility with common screen readers. Wireless range, latency and dropout tests in a busy 2.4 GHz room.

## Open items

- Q-019, Q-035 which braille protocols to support first. Default: the USB HID braille display standard and BRLTTY.
