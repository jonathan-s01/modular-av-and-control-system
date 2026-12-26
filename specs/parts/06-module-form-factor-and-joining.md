# 06 Module form factor and joining

Status: draft. Depends on D-002. Blocked in part by D-201 (power rail).

## Requirements

Size

- 06-R01 A module shall be 44.45 mm high, about 200 mm deep and 37.3 mm wide. Twelve side by side shall fit a 19-inch rack.
- 06-R02 Twelve modules total 447.6 mm. The rack opening is 450.85 mm, so the total tolerance for all gaps shall be under 3.25 mm. Each module width tolerance shall be within plus or minus 0.1 mm.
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
