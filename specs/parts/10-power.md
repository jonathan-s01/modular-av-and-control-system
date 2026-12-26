# 10 Power

Status: detailed draft, with one decision waiting: D-201.

## The open problem

Gigabit Ethernet uses all eight RJ45 wires, and so does 10 Gigabit. The bridge plug that joins side-by-side modules therefore has no spare wire for a shared power rail. CONCEPT.md describes both a shared low-voltage rail through the joint and PoE pass-through. The first needs separate contacts. The second needs power-sourcing circuitry in every module.

## Options for D-201 (analysis, not a decision)

Option A: separate power contacts beside the RJ45, carried by the bridge plug body or by the mounting plates. The rail is simple and cheap, supports high-draw modules, and keeps standard Ethernet cables working for spread-out groups. Cost: new contact design, and a risk of accidental contact with metal parts.

Option B: PoE only. Each module takes PoE from a switch or injector, and PoE passes through the chain with a power-sourcing stage per module. Uses only standard parts. Cost: heavy on parts and heat per module, a hard limit near 90 W on the whole chain, and amplifiers and hubs still need aux power.

Option C: a hybrid. Option A for side-by-side groups, PoE for modules alone on a cable, and aux power for heavy modules. This matches CONCEPT.md best.

Recommendation: option C. Jonathan has said to decide after the whole system is analyzed.

## Requirements that hold under every option

- 10-R01 A power-in module shall have an IEC mains input and a supply that feeds the chain both ways.
- 10-R02 An auxiliary power module shall add low-voltage power for high-draw modules such as amplifiers and hubs and may pass mains through from a power-in module.
- 10-R03 A small system shall be powered from USB-C Power Delivery.
- 10-R04 Outlet modules shall switch mains outlets under hub control, subject to electrical safety certification (Q-026).
- 10-R05 Battery modules shall be offered in several sizes, report charge and runtime to the hub, and may parallel behind one managed output stage.
- 10-R06 Each module shall report its power draw. The hub shall check the chain budget before a module is added and speak a warning when the budget runs out.
- 10-R07 No exposed contact shall carry more than a safe low voltage (target at or below 60 V DC) (Q-027).
- 10-R08 Mains parts shall carry the safety certification required in the place of sale before they ship.

## Failure behaviour

- On overload, the supply shall cut the first overloaded segment and report the position.
- A battery near empty shall warn at set levels and shut down cleanly.

# Detailed requirements (depth pass, 26 December 2026)

Everything here works under every option for D-201 unless it says otherwise.

## Power budgets (default values, to be set by prototype measurement)

- 10-R20 Power over Ethernet class: each module shall draw no more than 25 W at 802.3at (PoE+) power, and up to 60 W at 802.3bt (PoE++) for heavy modules. Typical audio I/O modules shall draw under 8 W.
- 10-R21 Under option A or C, the shared low-voltage rail shall be 24 V DC nominal, up to 5 A (default), giving 120 W per segment. Higher draw needs an auxiliary power module (10-R02).
- 10-R22 Amplifier modules shall never take power from the chain rail. An amplifier module needs a supply rated at about 1.4 times its output power (500 W output needs about 700 W).
- 10-R24 The auxiliary power module of 10-R40 supplies up to 480 W, so it serves amplifier modules up to about 300 W output. Larger amplifier modules shall have their own mains supply built in, with the mains safety certification of 10-R63, or shall take several auxiliary modules. Which is the baseline is open (Q-036).
- 10-R25 Contact ratings for the shared rail (06-R60), if option A or C is chosen: at least 5 A per contact pair at 24 V, with a temperature rise under 20 degrees C, and a test of 750 mating cycles.
- 10-R23 Every module shall report input voltage, current and temperature to the hub once per second.

## Power-in module

- 10-R30 A power-in module shall have an IEC C14 inlet, a fuse, an on switch, a supply rated 150 W at default, and shall feed the chain in both directions.
- 10-R31 It shall have soft start so a cold chain starts without exceeding the supply, with modules starting in order of position.
- 10-R32 It shall report mains presence and supply health, and shall switch off cleanly with a spoken message on overload, over-temperature or fault.

## Auxiliary power module

- 10-R40 It shall provide a second isolated low-voltage output of 48 V DC up to 10 A (default) for amplifiers and hubs, and a mains pass-through only if the module carries the safety certification.
- 10-R41 It shall have separate fuses per output and shall report their state.

## Battery module

- 10-R50 Battery modules shall use lithium iron phosphate cells, to avoid the thermal runaway risk of other lithium types (Q-032).
- 10-R51 Sizes shall be at least small (about 100 Wh), medium (about 300 Wh), and large (about 1000 Wh, with a hard limit set by air-travel rules).
- 10-R52 Each pack shall have a battery management system with over-charge, over-discharge, over-current, over-temperature, and short-circuit protection that works with no software.
- 10-R53 The module shall report charge percent, runtime estimate, state of health and temperature to the hub, and shall be spoken at 50, 20, 10 and 5 percent.
- 10-R54 Paralleling packs shall be behind one managed output stage so only one fused output reaches the chain.
- 10-R55 Battery modules shall switch to battery within 10 ms when mains is lost so that audio does not drop (a UPS function).

## Outlet module

- 10-R60 An outlet module shall switch mains outlets by relay or solid state, on hub command, in a defined sequence with a delay between outlets (default 500 ms), and in reverse order for turn-off.
- 10-R61 Every outlet shall have a current limit and an indicator, and the module shall report current per outlet.
- 10-R62 The module shall have a physical control that turns every outlet off at once without software.
- 10-R63 The module shall be designed and certified under the rules of the first market (Q-026) before it is sold. Documents for it shall say so plainly.

## USB-C Power Delivery

- 10-R70 A small system may be powered from USB-C PD at 20 V, up to 100 W. The hub or a power adapter module shall negotiate and convert it to the chain rail.
- 10-R71 The module shall refuse a source below its needed power and shall speak the reason.

## Power budgets in software

- 10-R80 The hub shall compute the total draw of each segment from module reports and show it, with remaining headroom.
- 10-R81 Adding a module that would exceed the segment budget shall be blocked in the plan view and shall be reported when it happens in practice.
- 10-R82 Power-up order and power-down order shall be set by the hub (outlet module and amplifiers last on, first off), with a plain-language setup.

## Safety

- 10-R90 All exposed contacts shall be at or below 60 V DC and shall be touch safe when unjoined (06-R62).
- 10-R91 Primary-to-secondary isolation shall meet the standard for the first market and be tested.
- 10-R92 A thermal cut-out shall protect every supply and every amplifier.

## Tests

- Cold start of 12 modules from a 150 W supply. Brown-out and recovery. Battery switchover time. Short circuit on every output. 24-hour run at full power with temperature logging.

## Open items

- D-201, D-205 (starter units that begin several columns: the limit is the unit's own supply input), D-207 (proposal: 24 V column supply), Q-026, Q-027, Q-032 battery chemistry. Default LiFePO4.
