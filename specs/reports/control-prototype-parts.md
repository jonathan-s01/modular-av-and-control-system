# PARTS TO PROTOTYPE THE MODULAR CONTROL SURFACE

Status: shopping list for a bench prototype. Prices are dated and are not cost figures for the design.

## Where this list differs from the specs

This list was written before the part files. Where they disagree, the part files win.

- Wiring. The suggested wiring below puts the data pair on pins 4 and 5 and 5 volts on pins 1 and 2. 01-R41 puts the data pair on pins 1 and 2, the enable line on pin 3, ground on pin 6 and the supply on pins 4 and 5. Follow 01-R41, so that a prototype block is never wired the wrong way round. See Q-008.
- Voltage. The bench setup uses 5 volts. 01-R60 says a nominal 12 volts for a real column.
- Switch chip. The list names a KSZ8563 board. The reference material review says that part is 10/100 only and that the Gigabit part is the KSZ9563.

Researched 13 December 2026, from CONCEPT.md in your modular-av-and-control-system repo.
Prices are in Canadian dollars before tax and shipping. Prices marked "checked" were read on the seller's page today. Prices marked "estimate" I could not confirm.

## WHAT THIS PROTOTYPE IS

I read "the modular control stuff" as the control surface, which is step 1 of the development path in CONCEPT.md section 9: microcontroller blocks on an RS-485 bus over Ethernet cable, touch-to-identify with speech, and a USB connection that shows up as MIDI and keyboard.

The bench setup this list builds:
- One column controller. It polls the blocks, holds the mapping, and plugs into your Mac by USB as a MIDI device and a keyboard.
- Three blocks: a 4-button block, a knob block, and a touch-sense test block.
- Ethernet patch cables between them, carrying the RS-485 pair, 5 volt power, ground and the discovery line.

If you meant the network and switch core of the AV modules instead, see PHASE 2 near the end.

Rough total for the must-haves: about 190 dollars. Tools add about 100 more if you don't already have them.

## ALIEXPRESS PRICES (added 13 December 2026)

I checked AliExpress search results in Canadian dollars with shipping set to Canada. Each part below has an "AliExpress option" line.
- Shipping cost and delivery time were not shown on the search pages, so I could not check them. Expect weeks rather than days.
- Some prices are welcome deals for a first order. Free shipping often needs 3 or more items from the same deal section.
- The STEMMA QT cables, relay module and W5500 board were not checked, because AliExpress kept asking for a "drag the slider" check.

Totals for the must-haves:
- All from Canada (the list as first written): about 190 dollars.
- Cheapest, using AliExpress wherever I found a price: about 110 dollars plus any shipping. This needs soldering headers on the Pico clones and the MPR121.
- Sensible mix: about 135 dollars. Genuine Picos, the Adafruit plug-in boards, switches and keycaps from Canada; RS-485 modules, RJ45 breakouts and the breadboard kit from AliExpress. No soldering, and the AliExpress parts are the simple low-risk ones.
- Logic analyzer: about 7 to 10 dollars from AliExpress instead of 15 to 20.

## PART 1: THE BRAINS (MUST-HAVE)

What it proves: every block runs its own small controller, and one controller runs the column and the USB side.

- Raspberry Pi Pico 2 with headers already soldered (called Pico 2 H or "Pico 2 with Header").
  Buy 4: one controller and three blocks. A fifth as a spare is optional.
  Price: 8.95 each at PiShop.ca, in stock (checked). About 36 dollars for 4.
  Why this board: cheap, very well documented, native USB that can be MIDI and keyboard at the same time, and it runs CircuitPython, where your code is a plain text file on a USB drive.
  Note: it uses a micro-USB cable, not USB-C.
  AliExpress option: RP2350 boards in the Pico 2 shape from about 4.29 each (for example a TENSTAR "RP2350 Pico2" board, 8000+ sold, rated 4.9). About 17 dollars for 4. Risks: headers usually come unsoldered, pin layout and flash size vary by seller, some have no mounting holes, and CircuitPython may need a different download than the official Pico 2 one. A listing that says "100% original Pico 2" was 18.38, dearer than PiShop, with only 5 sold, so skip that. If you don't want to solder, the PiShop board is the better buy.

## PART 2: THE RS-485 BUS OVER ETHERNET CABLE (MUST-HAVE)

What it proves: polling blocks over one twisted pair, the discovery cascade that records block order, and that ordinary Ethernet cables work as the one cable type.

- RS-485 to TTL transceiver module, 3.3 volt compatible, with automatic direction control.
  Buy 4, one per Pico.
  Example: XY-485 module, 10.00 each at Lee's Electronic (Vancouver). The page showed only 1 in stock when I checked (checked). Multipacks of MAX3485 modules on Amazon.ca are cheaper per piece (estimate: about 15 to 20 dollars for 5).
  Later: for real boards you would use a transceiver chip with a direction pin the Pico controls, such as a MAX3485 or THVD1450.
  AliExpress option: MAX3485 or MAX13487 auto-direction modules, about 1.50 to 4.30 each (several listings with hundreds sold, rated 4.6 to 5.0). About 8 to 17 dollars for 4. Pick one that says 3.3 volt and automatic flow control. Skip the very cheapest plain MAX485 boards (about 0.69): those are 5 volt parts and need a direction pin.

- RJ45 to screw terminal breakout boards.
  Buy 6: two per cable, for three cables.
  Options: SchmalzTech RJ45 screw terminal breakout with rubber feet at RobotShop, 12.99 US dollars each (checked, about 18 Canadian). Generic ones on Amazon.ca are much cheaper in packs (estimate: about 20 dollars for 4 to 6).
  Cheapest option of all: cut a spare patch cable in half and put the bare wires straight into screw terminals.
  AliExpress option: RJ45 socket to 8-pin screw terminal boards, about 1.40 to 1.75 each (one listing 134 sold, rated 4.9). About 9 to 11 dollars for 6. Low risk; they are simple boards. Check the listing says screw terminals, not solder pads.

- Short Ethernet patch cables. You likely have these already.

Suggested wiring for the 8 conductors (a starting point, change it as the design settles):
- Pins 4 and 5 (one twisted pair): RS-485 A and B.
- Pins 1 and 2: plus 5 volts.
- Pins 3 and 6: ground.
- Pin 7: discovery enable line (from the previous block to the next).
- Pin 8: ground or spare.

Safety: until you build the "no power until confirmed" switch, these cables carry 5 volts on pins that a network switch also uses. Mark your prototype cables by touch, for example with a band of tape or a bump dot on each plug, so they never go into a real Ethernet port.

## PART 3: CONTROLS THAT PLUG IN WITHOUT SOLDERING (MUST-HAVE)

These boards use Adafruit's STEMMA QT plug (also called Qwiic): a small keyed 4-pin plug you push in by feel. Several can share one cable chain.

- Adafruit NeoKey 1x4 QT: four mechanical key switch sockets, each with an RGB light. This is your 4-button block and a first test of RGB status and swappable tops.
  Price: 9.95 US dollars at Adafruit, out of stock there when I checked (checked). Estimate about 14 dollars in Canada; check PiShop.ca or DigiKey.ca.
  Needs switches and keycaps, sold separately:
  - Kailh clicky white key switches, 10 pack, 11.95 at PiShop.ca, in stock (checked).
  - Translucent keycaps for MX switches, 10 pack, 8.95 at PiShop.ca, in stock (checked). These fit the same stem your 3D-printed tactile tops would use.

- Adafruit I2C rotary encoder board with an RGB light. This is your knob block.
  Buy 2.
  DigiKey.ca lists Adafruit 5880 at 12.69 each, 1163 in stock (checked). I believe 5880 is the version with the encoder already fitted, but the DigiKey page did not say so. Please check the listing says "encoder included" before ordering.
  Avoid Adafruit 4991 (9.55 at DigiKey.ca) unless you want to solder: it comes without the encoder.
  AliExpress option: plain KY-040 encoder modules, about 1.50 to 3.60 each (one listing 1000+ sold, rated 4.8; the 1.46 price is a first-order deal). They have no RGB light and no STEMMA QT plug, so each takes 3 or more Pico pins and jumper wires. The Adafruit board is easier for a plug-in knob block.

- Adafruit MPR121 12-key capacitive touch sensor, STEMMA QT version (Adafruit 1982). This proves touch-to-identify: touch a metal knob or a foil pad and hear what it does.
  Price: estimate about 12 dollars. Check PiShop.ca or DigiKey.ca.
  Free alternative for a first try: the Pico can sense touch with just a 1 megohm resistor per pad (CircuitPython's touchio). The MPR121 is more reliable.
  AliExpress option: MPR121 breakout boards, about 2 to 3.50 each. These have no STEMMA QT plug, so you wire 4 jumpers and usually solder a row of header pins first. Same chip and same CircuitPython library.

- STEMMA QT cables, including a few "STEMMA QT to male jumper" cables, because the Pico has no STEMMA QT socket of its own.
  Estimate about 8 dollars for a handful.
  AliExpress option: not checked yet (search "SH1.0 4 pin cable" or "Qwiic cable").

## PART 4: BENCH BASICS (MUST-HAVE IF YOU DON'T HAVE THEM)

- Solderless breadboard and a pack of male-to-male and male-to-female jumper wires. Estimate about 15 dollars on Amazon.ca.
  AliExpress option: an 830-hole breadboard with 65 jumper wires for about 3.09 (20000+ sold, rated 4.9). Jumper wire packs were often offered free with another purchase. Low risk.
- A powered USB hub, or a 5 volt USB power supply, to power the chain. For the first tests, the controller Pico can feed 5 volts down the cable from your Mac's USB port, as long as you only run a few blocks.

## PART 5: TOOLS THAT MAKE THIS EASIER (STRONGLY SUGGESTED)

- USB logic analyzer, 8 channel, 24 MHz. Lets you see what is actually on the RS-485 and I2C lines. It works with sigrok-cli, which is a command-line program, so the decoded output reads well on a braille display.
  Estimate about 15 to 20 dollars on Amazon.ca. I could not open Amazon's pages to confirm.
  AliExpress option: the same 24 MHz 8 channel clone for about 6.40 to 10.50 (listings with 1000 to 2000+ sold, rated 4.8 to 4.9). These are the usual clones that sigrok supports. An open-source WeAct version is about 16.

- Talking multimeter. A 2023 review by the Blind Arduino Project recommends the MPJA 35042 TE at about 40 US dollars (price from 2023, not checked today). They advised skipping the Zotek ZT-5566SE because its speech and app were not usable with VoiceOver.

- Screw terminal board for the Pico, so you can find each pin by counting terminals instead of breadboard holes.
  52Pi screw terminal board at RobotShop Canada, 22.84 (checked). One for the controller is enough.

## PART 6: LATER, ONCE THE BASICS WORK

- Motorized fader: Bourns PSM60-081A-103B2, 10k, motorized, 33.88 at DigiKey.ca, 508 in stock (checked).
  You also need a small motor driver board, such as a DRV8833 or TB6612 breakout (estimate about 8 to 10 dollars), and a supply for the motor (the datasheet gives the motor voltage, often around 10 volts for this type). Touch on the fader cap would come from the MPR121.

- Power switch per connector, for the safety rule that no power goes onto a connector until the other end is confirmed. A small load switch or P-channel MOSFET per port. Price depends on the design you choose.

- Higher bus voltage. If you decide to send 12 or 24 volts down the cable instead of 5, each block needs a small step-down regulator. Estimate about 8 to 12 dollars each.

- Small OLED displays (SSD1306, STEMMA QT versions exist) for channel-strip display blocks. Estimate about 12 to 18 dollars each.

## PHASE 2: THE AV MODULE CORE (NOT NEEDED FOR THE CONTROL SURFACE)

Only if you want to start on the network side: controller-to-controller links over raw Ethernet frames, the control gateway, PTP timing and the bypass relay.

- WIZnet W5500-EVB-Pico (sold by SparkFun as 19958): a Pico with a wired Ethernet chip that can send raw Layer 2 frames. Good for testing column controllers joined by Ethernet.
  23.04 at DigiKey.ca, 11 in stock (checked).
  AliExpress option: not checked yet.

- STM32 NUCLEO-H563ZI: a board with an Ethernet port whose hardware can timestamp PTP packets. Good for a first PTP test.
  43.50 US dollars at ST's online store (checked, about 60 Canadian). Also sold by DigiKey.

- Bypass relay test: a second cheap board (another Pico) as the independent watchdog, plus a 4-channel relay module to bridge a 100 megabit link. Estimate about 10 dollars for the relay module. Gigabit bypass needs all 4 pairs and better relays, so start at 100 megabit.
  AliExpress option: not checked yet.

- Ethernet switch chip evaluation boards are expensive. Hold off:
  - Microchip EVB-KSZ8563 (3 ports with PTP support, close to your 3-port module design): about 170 euros before VAT on DigiKey (checked), roughly 275 Canadian dollars, and it plugs into a separate host board.
  - Microchip EVB-KSZ9477-1 (gigabit, full PTP): 690.12 at DigiKey.ca, out of stock until January 2027 (checked).

## WHAT IS STILL UNDECIDED IN THE DESIGN, AND HOW IT CHANGES THIS LIST

1. Which microcontroller goes in each block.
   If you pick a chip with built-in touch sensing, such as an ESP32-S3 (estimate 12 to 20 dollars per board), the MPR121 drops out but each block costs more. The Pico 2 is the cheapest place to start.

2. How blocks join side by side (RJ45 bridge plug, magnetic pogo pins, or USB-C shaped connectors).
   This doesn't change the bench prototype. RJ45 cables test the same signals.

3. What voltage the bus carries.
   5 volts needs nothing extra on the bench. 12 or 24 volts adds a regulator per block (Part 6).

4. Whether the column controller and the main controller (USB, mapping) are one board or two.
   For the prototype one Pico does both. Splitting them later adds one more Pico.

5. How column controllers join each other (raw Layer 2 frames).
   Only matters once you have two columns. The W5500 board in Phase 2 covers it.

6. How the "no power until confirmed" safety switch works.
   Until it is designed, keep prototype cables marked and away from real network gear.

## SOFTWARE (FREE)

- CircuitPython for the Pico 2: has USB MIDI and USB keyboard built in, plus Adafruit libraries for the NeoKey, encoder and MPR121 boards. Your code is a text file on a USB drive.
- For speech on touch, the simplest first version: the controller sends "touched knob 1, gain" over USB serial, and a short script on your Mac speaks it with the say command.
- Later, the Pico C SDK with TinyUSB if you need more speed.

## WHERE TO BUY IN CANADA

- PiShop.ca: Raspberry Pi boards, Adafruit boards, key switches, keycaps.
- DigiKey.ca: Adafruit boards, faders, development boards.
- Lee's Electronic (Vancouver): RS-485 modules and small parts.
- RobotShop Canada: screw terminal breakouts.
- Amazon.ca: multipacks of modules, cables, breadboards, logic analyzer.
- Note: Elmwood Electronics in Toronto has stopped taking orders, so skip it.
