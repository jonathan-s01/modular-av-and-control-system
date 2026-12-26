# 06 Module form factor and joining

Status: detailed draft (the detailed section is at the end of this file). Depends on D-002. Blocked in part by D-201 (power rail).

## Requirements

Size

- 06-R01 A module shall be 44.45 mm high, about 200 mm deep and 37.3 mm wide. Twelve side by side shall fit a 19-inch rack.
- 06-R02 Twelve modules total 447.6 mm. The rack opening is 450.85 mm, so the total tolerance for all gaps shall be under 3.25 mm. Each finished module width shall lie between 37.20 and 37.30 mm (06-R30).
- 06-R03 Modules may be whole multiples of the width or height, and deeper where parts need it.
- 06-R04 Modules shall be metal plates joined by flush countersunk screws of standard sizes. Soldering shall be kept to a minimum so parts can be replaced.
- 06-R05 Each module shall have an RGB status LED that also identifies it to software, and the identity shall also be spoken or written by software.

Joining

- 06-R10 Each module shall have a female RJ45 jack at the exact centre of its left and right sides, so it can face front or back.
- 06-R11 Adjacent modules shall join by a short rigid male-to-male RJ45 bridge plug. One version shapes the body as an alignment key (H or D profile).
- 06-R12 Any standard Ethernet patch cable shall also link modules.
- 06-R13 Mechanical load shall be carried by small metal plates in recessed grooves about 10 mm wide at the front and back of top and bottom, with one screw per module. The connector shall carry no mechanical load.
- 06-R14 Each jack shall float 0.2 to 1 mm in each direction and connect to the board by short flexible wiring, and shall be replaceable alone.
- 06-R15 Shared power between joined modules is undecided. See D-201. Until decided, the spec assumes no power passes the bridge plug, and each module takes PoE.

Accessories

- 06-R20 Rack ears, row jumpers, desktop feet, side and wall brackets, and multi-layer brackets shall be provided. In-wall mounting may use a chassis with a 90-degree faceplate or a slim wall-plate module.
- 06-R21 Swappable connector plates shall let one module offer XLR, quarter-inch, Phoenix or Euroblock, or Speakon.

## Accessibility

- Connectors shall differ in a way that can be found by touch. The front shall be distinguishable from the back by touch.

## How it will be tested

- Prototype a full 12-module row with repeated assembly, transport, and a mismatch tolerance test.

## Alternatives not chosen

- Blind-mate floating connectors. Pogo contact joints.

# Detailed requirements (depth pass, 26 December 2026)

Values marked default may change with the prototype row test (D-201 affects power joining only).

## Dimensions and tolerances

- 06-R30 Nominal module width shall be 37.30 mm, with the finished width between 37.20 and 37.30 mm. Twelve modules at maximum width total 447.6 mm, leaving 3.25 mm in the 450.85 mm rack opening (06-R02). Any rack ear or mounting bracket shall hold the row without forcing modules together.
- 06-R31 Nominal height shall be 44.45 mm (1U) with a tolerance of minus 0.3 and zero millimetres. Multiples shall be 88.90 mm for 2U.
- 06-R32 Nominal depth shall be 200 mm, plus or minus 1 mm, measured from front plate to rear plate. A deeper variant shall add 50 mm steps (250, 300 mm).
- 06-R33 Front and rear plates shall be flat within 0.3 mm over their width, so a row looks and feels straight.
- 06-R34 The side jacks shall sit at the exact centre of the side face, within 0.2 mm in height and depth, so a reversed module still lines up (06-R10).

## RJ45 jack and bridge plug

- 06-R40 The jack shall be a standard shielded RJ45 8P8C, rated for at least 750 insertions.
- 06-R41 The bridge plug shall be male-to-male with shielded contacts, sitting inside both jacks with its length set by the jack depth (about 25 mm overall), and shaped as an alignment key (an H or D profile).
- 06-R42 The plug shall be released by a recessed latch that can be pressed with a tool or a fingertip. It shall not unlatch by pulling on the modules.
- 06-R43 The floating jack shall move at least 0.5 mm in each direction and shall return to centre. Flexible wiring shall survive 10,000 movements.
- 06-R44 A standard Ethernet patch cable shall give the same electrical result as a bridge plug (06-R12). Both shall support 1 gigabit and 10 gigabit links over short lengths, tested to category 6A where the tier requires it.
- 06-R45 An unplugged jack shall be protected from dust and from objects that could short it, by a cap that is also held by touch.

## Fastening plates

- 06-R50 Fastening plates shall be 1.5 mm steel, about 10 mm wide and long enough to cross the joint between two modules, with two M3 screws per plate (one per module).
- 06-R51 Four plates shall hold each module pair, at the front and back of top and bottom, in recessed grooves so the plates sit flush.
- 06-R52 A plate shall carry the full joining load. A joined row shall survive a 50 N sideways force at the first module, and a 5 kg load hung from a module end for 60 seconds, without separating or damaging a jack (default, to be set by test).
- 06-R53 Screws shall be countersunk, of at most two standard sizes across the whole system, and be reachable with one hex key size.

## Power joining (waiting on D-201)

- 06-R60 If option A or C is chosen, power contacts shall sit in a keyed housing beside the jack and shall not touch unless the modules are fully joined. The contact voltage and current rating are set in part 10.
- 06-R61 If option B only, no joining contact beyond the RJ45 shall exist.
- 06-R62 A powered contact shall be touch safe: no exposed pin shall carry voltage when a module is unjoined.

## Rack and accessories

- 06-R70 Rack ears shall attach to a row of up to 12 modules, hold them to the 19-inch spacing, and fit standard rack screws.
- 06-R71 Row jumpers shall link the end of one rack row to the start of the next through the gap beside the rails, shielded, short, and no longer than 300 mm.
- 06-R72 Desktop feet shall have a non-marking pad and be adjustable by 3 mm.
- 06-R73 Side and wall brackets shall hold a row to a wall or a desk edge and allow a module to be removed from the front.
- 06-R74 A multi-layer bracket shall allow two or three rows to be stacked with no more than 1 mm between layers.
- 06-R75 In-wall chassis: shall hold one module vertically between wall studs with a 90-degree faceplate that carries only user jacks. The alternative slim wall-plate module shall fit a standard electrical box (Q-031).

## Connector plates

- 06-R80 A swappable connector plate shall hold up to the width of the module. It shall be fastened with two screws, and shall have an electrical identifier that reports the plate type to the module.
- 06-R81 The module shall refuse to enable phantom power if a plate that cannot take it is fitted, and shall announce this.
- 06-R82 Plate types shall include XLR, quarter-inch, Phoenix or Euroblock, Speakon, RCA, and headphone jacks.

## Labelling and touch

- 06-R90 Each module shall have a printed and a raised label on the front for function, using plain words, and a braille label where the face allows.
- 06-R91 Front and back shall be distinguishable by touch: the front plate shall have a raised edge on one side.
- 06-R92 Module LED shall be visible from the front and the side. It shall show states in 06-R93 and all states shall also be spoken.
- 06-R93 LED states: off, identify (white blink), normal (dim green), fault (red), updating (blue blink), no link (amber).

## Environment

- 06-R100 Operating range 0 to 40 degrees C and 5 to 85 percent humidity without condensing (default).
- 06-R101 Modules shall be cooled by convection where possible. A fan shall be used only where needed, and shall be low-noise and replaceable.

## Tests

- Fit-up of a full 12-module row, 20 times, with at least three people assembling.
- Tolerance stack-up for 12 modules with every dimension at its worst case.
- Pull, shear and drop tests of the joint.
- 750 insertion test of the jack and plug.

## Open items

- Q-031 Slim wall plate versus in-wall chassis, which to build first. Default: in-wall chassis.
- D-201 power joining.
