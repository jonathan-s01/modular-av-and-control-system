# 09 Discovery and control protocols

Status: draft. Depends on D-005. Open: Q-025.

## Requirements

- 09-R01 A module shall take an address from DHCP, or assign itself a link-local address when no router exists.
- 09-R02 A module shall announce its name and capabilities by mDNS and DNS-SD, for example "two-channel microphone input".
- 09-R03 The hub shall map physical order using LLDP neighbour information and show it to the user.
- 09-R04 Hub-less mode: two or more powered modules without a hub shall find each other and pass audio automatically like a digital snake. A computer on an ordinary network shall be able to open a simple routing page to patch inputs to outputs and set gain and phantom power.
- 09-R05 Control shall use OSC for simple control and AES70 as the professional standard. SSH shall serve administration and firmware.
- 09-R06 Each hub, and each module in hub-less mode, shall serve its own accessible web interface, with no app installation.
- 09-R07 Third-party systems (Crestron, AMX, Control4, Home Assistant) shall discover modules by mDNS and control them by OSC, AES70 or plain TCP. Drivers may be published.
- 09-R08 An open SDK and published specifications shall let anyone make compatible modules and software.
- 09-R09 Every OSC address and AES70 object shall be documented in a published machine-readable list (Q-025).
- 09-R10 A module in a firmware update shall keep the last good image and roll back on failure.

## Software status

Switchboard has AES70, OSC, MQTT and other drivers, tested only against simulated devices. AES70 and mDNS discovery of real modules is not started and needs a real hub.

## Accessibility

- Web interfaces shall pass the accessibility rules in part 00, including full keyboard use.

## Failure behaviour

- Address conflict: the later module picks a new link-local address and reports it.
