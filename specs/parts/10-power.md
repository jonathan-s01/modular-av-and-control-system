# 10 Power

Status: draft with one decision waiting: D-201.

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
