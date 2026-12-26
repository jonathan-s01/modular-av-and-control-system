#!/usr/bin/env python3
"""Generate one sheet per catalogue module into specs/modules/. Run from the specs folder.
Edit the table below, not the generated files."""
import os

# slug, name, group, class (M or L), channel options, connectors, typical watts, special rules (list)
M = [
("mic-xlr","XLR microphone input","Audio inputs","M","1, 2, 4, 8","XLR female","4",["Phantom power 48 V per channel, off at start, second confirmation to enable (09-R43).","Gain 0 to 60 dB in 1 dB steps, pad, polarity, high pass filter.","Equivalent input noise target minus 125 dBu, to be measured."]),
("mic-combo","Combination XLR and quarter-inch mic or line input","Audio inputs","M","1, 2, 4, 8","Combination XLR and quarter-inch","4",["Detects line or microphone use by the jack and reports it.","Same gain and phantom rules as the XLR microphone input."]),
("line-in-balanced","Stereo quarter-inch balanced line input","Audio inputs","M","2, 4, 8","Quarter-inch TRS","3",["Input level range plus 24 dBu maximum.","Ground lift option."]),
("line-in-stereo-mixed","Stereo line input with eighth-inch and quarter-inch jacks","Audio inputs","M","2","Eighth-inch and quarter-inch","2",["Both jacks shall not feed at once. The module shall report which is in use."]),
("instrument-in","Instrument (high impedance) input","Audio inputs","M","1, 2, 4","Quarter-inch","3",["At least 1 megohm input impedance. Gain minus 10 to 40 dB."]),
("instrument-in-thru","Instrument input with through output","Audio inputs","M","1, 2","Quarter-inch in, quarter-inch through","3",["Through output is a direct, buffered copy and works with power off where practical."]),
("phono-in","Phono input with RIAA preamplifier","Audio inputs","M","2","Stereo RCA","3",["Moving magnet and moving coil gain options.","RIAA accuracy within 0.5 dB."]),
("wireless-rx","Wireless receiver input","Audio inputs","L","2, 4","Antenna jacks, XLR or network","8",["Aim to work with a range of wireless microphones. The supported list shall be published with tested models.","Reports signal, battery of transmitter where the protocol allows."]),
("channel-strip-analogue","Analogue channel strip","Audio inputs","M","1, 2","XLR in, XLR out","10",["Real analogue equaliser and compressor under digital control, with recall of every setting.","Digital control shall be reachable by touch-identify and speech."]),
("line-out-xlr","XLR line output","Audio outputs","M","2, 4, 8","XLR male","3",["Maximum output plus 24 dBu. Mute shall be silent."]),
("line-out-balanced","Balanced quarter-inch stereo output","Audio outputs","M","2, 4","Quarter-inch TRS","3",[]),
("line-out-unbalanced","Unbalanced quarter-inch and eighth-inch output","Audio outputs","M","2","Quarter-inch and eighth-inch","2",[]),
("headphone-out","Headphone output","Audio outputs","M","2","Quarter-inch and eighth-inch","4",["At least 100 mW into 32 ohms.","Output level limit set by the hub, spoken when reached."]),
("headphone-out-knob","Headphone output with push-button knob","Audio outputs","M","2","Quarter-inch and eighth-inch","4",["Knob has a touch ring and a push button. The push function is set by mapping.","Touching the knob announces its function without changing it."]),
("amplifier","Class D amplifier module","Audio outputs","L","2, 4","Swappable plate: quarter-inch, Speakon, terminals","up to 1400",["Power levels up to about 1000 W per module. Never powered from the chain rail (10-R22). Over about 300 W it needs its own mains supply or several auxiliary modules (10-R24, Q-036).","Monitors temperature, clipping, load and DC offset, and reports all by speech.","Protects against short circuit, over-temperature and DC. Muting at turn-on and turn-off shall be silent."]),
("iem-wireless-out","Wireless in-ear monitor output","Audio outputs","L","2, 4","Antenna jacks","10",["Radio parts shall be certified before sale (05-R64)."]),
("speaker-management","Speaker management module","Audio outputs","L","2, 4, 8","XLR","8",["Crossovers, equaliser, delay and limiting per output, with a protected limiter setting that needs the admin to change."]),
("rca-io","RCA stereo input and output","Other audio","M","2","RCA","2",[]),
("spdif-io","S/PDIF input and output, coaxial and optical","Other audio","M","2","RCA coax, TOSLINK","3",["Sample rate converter for inputs not in time with the system."]),
("aes3-io","AES3 input and output","Other audio","M","2, 8","XLR","3",["Sample rate converter on inputs."]),
("midi-io","MIDI input and output","Other audio","M","1 port each","5-pin DIN","1",[]),
("bridge-dante","Dante bridge","Other audio","L","up to 64","RJ45","8",["Dante in AES67 mode where possible. Licensing for Dante shall be checked before sale."]),
("bridge-aes50","AES50 bridge","Other audio","L","up to 48","RJ45","8",[]),
("bridge-aes67","AES67 bridge","Other audio","L","up to 64","RJ45","6",[]),
("bridge-avb-milan","AVB and Milan bridge","Other audio","L","up to 64","RJ45","8",[]),
("intercom","Intercom module","Other audio","M","1 or 2 headsets","TRRS headset jack","3",["Full duplex over the network with a talk button, and tones that are paired with speech."]),
("video-hdmi","HDMI input and output","Video","L","1","HDMI","10",["Reads and reports the display's capabilities (EDID).","Uses the intra-frame codec of 08-R90."]),
("video-sdi","SDI input and output","Video","L","1","BNC","10",[]),
("video-dvi","DVI input and output","Video","L","1","DVI","10",[]),
("video-analogue","Analogue video input and output","Video","L","1","Component, VGA, S-Video","10",[]),
("video-hdbaset","HDBaseT input and output","Video","L","1","RJ45","15",["Carries video and control over one cable to remote displays."]),
("video-encoder","Hardware video encoder","Video","L","1 to 4 streams","RJ45","15",["Hardware encode for streaming without a hub upgrade."]),
("media-server","Simple media server","Video","L","1 or 2 streams","RJ45, USB","10",[]),
("dmx-io","DMX input and output","Lighting and show control","M","1 universe each","5-pin XLR","3",["512 channels per universe, a refresh rate that the person can set."]),
("artnet-sacn-gateway","Art-Net and sACN gateway","Lighting and show control","M","up to 4 universes","RJ45, XLR","3",[]),
("timecode-io","LTC and MIDI timecode input and output","Lighting and show control","M","1","XLR, DIN","2",[]),
("gpio","GPIO module","Lighting and show control","M","8 in, 8 out","Euroblock","2",["Inputs isolated. Outputs open collector, rated shown on the sheet."]),
("relay","Relay module","Control and automation","M","4, 8","Euroblock","3",["Contacts rated for the stated voltage and current. State is reported."]),
("motor-control","Motor control module","Control and automation","M","1 or 2 motors","Euroblock","10",["For screens and blinds, with limit switch inputs and stall detection."]),
("rs232","RS-232 module","Control and automation","M","1, 2","DB9 or Euroblock","1",[]),
("ir","Infrared module","Control and automation","M","2 out, 1 in","Eighth-inch emitters","1",[]),
("solenoid-driver","Solenoid and actuator driver","Control and automation","M","2, 4","Euroblock","10",[]),
("control-gateway","Control gateway","Control and automation","M","1 column","RJ45","3",["Starts a control column anywhere on the AV chain (03-R73)."]),
("usb-computer","USB computer connection","Computer, USB and media","L","up to 32","USB-C","5",["Class-compliant audio and video with no driver (12-R01)."]),
("usb-over-network-in","USB over the network, input","Computer, USB and media","L","1 device","USB-A","5",["Captures keyboard, mouse or touch screen."]),
("usb-over-network-out","USB over the network, output","Computer, USB and media","L","1 device","USB-C","5",["Emulates the device itself with USB On-The-Go and the Linux gadget framework. No software on the computer."]),
("usb-host","USB host module","Computer, USB and media","L","1 device","USB-A","6",["Exposes a class-compliant audio or video device to the network."]),
("ethernet-connection","Ethernet connection module","Computer, USB and media","M","1 port","RJ45","2",["Offers a normal Ethernet port on the general VLAN only."]),
("media-player","Media module with USB and SD slots","Computer, USB and media","L","stereo","USB-A, SD","5",["Plays audio, video and text files from removable media."]),
("bluetooth","Bluetooth module","Computer, USB and media","L","2","Antenna","4",["Audio in and out and control devices such as keyboards and braille displays."]),
("arduino","Arduino-compatible module","Computer, USB and media","M","n/a","USB-C, headers","3",["Runs community programs in isolation. It shall not touch the network except through the module's API."]),
("extra-processing","Additional processing module","Computer, USB and media","L","n/a","RJ45","20",["Adds effects and computing power."]),
("power-in","Power-in module","Infrastructure","M","n/a","IEC C14","150 output",["See part 10 (10-R30 to R32)."]),
("aux-power","Auxiliary power module","Infrastructure","M","n/a","Low-voltage out","up to 480 output",["See part 10 (10-R40, R41)."]),
("outlet","Outlet module","Infrastructure","M","4, 8","Mains outlets","n/a",["See part 10 (10-R60 to R63). Not sold before certification."]),
("battery","Battery module","Infrastructure","M","n/a","Low-voltage out","n/a",["See part 10 (10-R50 to R55)."]),
("blank","Blank module","Infrastructure","none","n/a","None","0",["Passes the chain through with the two jacks joined. May contain a drawer or shelf."]),
("switch-module","Switch module","Infrastructure","M","n/a","RJ45 ports","10",["Off-the-shelf managed switch in the module form factor."]),
]

COMMON = [
"Mechanical: module form factor and joining as part 06.",
"Power: the stated typical draw shall be reported to the hub once per second (10-R23).",
"Network, timing and streams as parts 08 and 09. Control by OSC and AES70.",
"Identification: the LED states of 06-R93, each also spoken or written by software, and identify by flashing.",
"Firmware updates: signed, with trial boot and rollback (07-R50, 07-R51).",
"Faults: reported by position as part 11, and never by light alone.",
"Accessibility: every setting is reachable by the web interface with a screen reader and by mapped controls. Names describe function, never a printed label or a look.",
]

os.makedirs("modules", exist_ok=True)
idx = ["# Module sheets", "", "One sheet per catalogue module, generated from tools/make_module_sheets.py. Status of every sheet: outline with defaults, nothing built.", "", "Edit the table in the script and run it again. Do not edit the sheets by hand.", ""]
group = None
for slug, name, g, cls, ch, conn, w, special in M:
    if g != group:
        idx += ["", "## " + g, ""]
        group = g
    idx.append("- [%s](%s.md)" % (name, slug))
    cname = {"M":"M (microcontroller)","L":"L (embedded Linux)","none":"none"}[cls]
    out = ["# %s" % name, "", "Status: outline, nothing built. Group: %s." % g, "", "## Summary", "",
           "- Channel or port options: %s." % ch,
           "- Connectors: %s." % conn,
           "- Processor class: %s (07-R30, 07-R31)." % cname,
           "- Typical power draw in watts: %s (default, to be measured)." % w, "",
           "## Requirements specific to this module", ""]
    if special:
        for i, t in enumerate(special, 1):
            out.append("- MOD-%s-R%02d %s" % (slug, i, t))
    else:
        out.append("- None yet beyond the common requirements.")
    out += ["", "## Common requirements", ""] + ["- " + c for c in COMMON]
    out += ["", "## Quality tiers", "",
            "- Offered in several tiers (07-R08). Tier names and measured figures are set when prototypes exist. Specifications for each tier shall be measured, not promised.", "",
            "## Tests", "",
            "- Audio or signal measurements against the module's targets, a 24-hour soak, a pull-the-plug test, and a screen reader walkthrough of its web page.", ""]
    open("modules/%s.md" % slug, "w").write("\n".join(out))
open("modules/README.md", "w").write("\n".join(idx) + "\n")
print(len(M), "sheets")
