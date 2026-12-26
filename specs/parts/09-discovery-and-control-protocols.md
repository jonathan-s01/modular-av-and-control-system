# 09 Discovery and control protocols

Status: detailed draft (the detailed section is at the end of this file). Depends on D-005. Open: Q-025.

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

# Detailed requirements (depth pass, 26 December 2026)

## Addressing and names

- 09-R20 A module shall request an address by DHCP for 10 seconds. If none arrives it shall use a link-local address (169.254.x.x) and shall check for conflicts by ARP.
- 09-R21 The hostname shall be the type and the last 6 hexadecimal digits of the serial, for example "mic-in-2ch-a1b2c3". The user-facing name shall be set by the person and shall be stored on the module.
- 09-R22 Names shall be unique in a system. The hub shall reject duplicates and offer a numbered alternative.

## mDNS and DNS-SD

- 09-R30 A module shall publish the service type "_modav._tcp" with TXT records: type code, name, class (M or L), firmware version, protocol version, channel counts, and a capability list. A module shall also publish "_osc._udp", "_oca._tcp" and "_http._tcp" where it has them.
- 09-R31 Capability text shall be plain, for example "two-channel microphone input", for people reading discovery lists.
- 09-R32 A module shall answer queries within 200 ms and shall announce itself at start-up, at name changes and every 60 seconds.
- 09-R33 LLDP shall carry the system name, the port and the chassis serial so the hub can build the physical order. A module shall send an LLDP frame every 5 seconds on both ports.
- 09-R34 The hub shall build the physical order from LLDP and compare it with the last known order. Any change shall be spoken and listed.

## Hub-less operation

- 09-R40 With no hub, the module with the lowest serial in a chain shall act as the coordinator for the web page and stream setup. If it leaves, the next lowest shall take over.
- 09-R41 Without a hub, input modules shall send multicast streams, and output modules shall automatically subscribe to inputs in order of position ("digital snake" mode), where the person has not set routes.
- 09-R42 The routing page shall list inputs and outputs by name and position, and allow patching by keyboard. It shall set gain, phantom power, mute and name. It shall run without any installed app.
- 09-R43 Phantom power shall need a second confirmation to enable, and shall never turn on at start without the person's earlier setting.

## OSC

- 09-R50 Modules shall accept OSC 1.0 over UDP, with optional TCP framing using SLIP. The port default is 8000 for UDP and 8001 for TCP (Q-034).
- 09-R51 Addresses shall follow the pattern /module/{name}/{section}/{index}/{parameter}. Every address shall be documented in the machine-readable list (Q-025).
- 09-R52 Every settable parameter shall have a matching query that returns its value, type, range, unit and a plain-language name.
- 09-R53 A module shall accept subscriptions and send changes for at most 100 parameters, and shall limit meter data to 20 updates per second per subscriber.

## AES70

- 09-R60 Modules shall implement AES70 (OCA) as a device, with the standard classes for gain, mute, switch, level sensor, and network objects, and project classes for the rest.
- 09-R61 Discovery shall use DNS-SD as AES70-3 defines. Connections shall use TCP with TLS where the device can.
- 09-R62 Object numbers shall be stable across firmware versions, and every object shall have a role name that a person can read.
- 09-R63 The block structure shall let a controller get the object list in one request (Switchboard's verify item A70-3 notes that not all devices implement this).

## Third-party control

- 09-R70 A plain TCP command port shall accept text lines for modules that cannot use OSC or AES70, with the same parameters as OSC. Default port 9000, off until enabled.
- 09-R71 Published drivers for Crestron, AMX, Control4 and Home Assistant shall be kept in a separate repository and shall use the machine-readable list.

## Web interface

- 09-R80 Each module in hub-less mode, and each hub, shall serve a web interface over HTTP and HTTPS, with a self-signed certificate that the person can replace.
- 09-R81 The interface shall be a single page that works without a script blocker problem for screen readers: real headings, labelled controls, live regions for changes, keyboard shortcuts documented on the page.
- 09-R82 It shall follow the accessibility baseline of part 00 and shall pass automated checks and manual testing with VoiceOver, TalkBack, NVDA and Orca.

## Security

- 09-R90 Control access shall need pairing as in part 03. Open mode, with no pairing, shall exist only for an isolated network and shall need the admin to enable it, with a spoken warning.

## Open items

- Q-025, Q-034 default OSC ports.

## Tests

- Discovery with 1, 12 and 100 devices. Conflict handling. AES70 interop with an existing controller. Screen reader review of the routing page.
