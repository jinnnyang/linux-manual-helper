---
title: packetforge-ng(1) - Linux man page
source: "https://linux.die.net/man/1/packetforge-ng"
---

# packetforge-ng(1) - Linux man page

## Name

packetforge-ng - forge packets: ARP, UDP, ICMP or custom

## Synopsis

**packetforge-ng** <mode> <options>

## Description

**packetforge-ng** is a tool designed to forge ARP-request, UDP, ICMP or custom packets.

## Options

*-H,* --help
: Shows the help screen.

*-p* <fctrl>
: Set frame control word (hex)

*-a* <bssid>
: Set Access Point MAC addres

*-c* <dmac>
: Set Destination MAC address

*-h* <smac>
: Set Source MAC address

*-j*
: set FromDS bit

*-o*
: clear ToDS bit

*-e*
: disable WEP encryption

*-k* <ip:[port]>
: Set source IP (and port)

*-l* <ip:[port]>
: Set destination IP (and port)

*-w* <file>
: Write packet to this pcap file

*-r* <file>
: Read packet from this pcap file

*-y* <file>
: Read PRGA from this file

*-t* <ttl>
: Set Time To Live in IP-Header

*-s* <size>
: Set size of the generated null packet.

*-0,* --arp
: Forge an ARP packet

*-1,* --udp
: Forge an UDP packet

*-2,* --icmp
: Forge an ICMP packet

*-3,* --null
: Forge a llc null packet

*-9,* --custom
: Build a custom packet, requires -r to read an unencrypted frame out of a pcap file.

## Example

**packetforge-ng** -y test.xor -a 00:09:5b:12:40:cc -h 00:10:2a:cb:30:14 -k 192.168.1.100 -l 192.168.1.1 -w arp-request.cap

## Author

This manual page was written by Thomas d'Otreppe. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.

## See Also

*****[ivstools](https://linux.die.net/man/1/ivstools)** (1)***  
*****[airmon-ng](https://linux.die.net/man/1/airmon-ng)** (1)***  
*****[airdecap-ng](https://linux.die.net/man/1/airdecap-ng)** (1)***  
*****[aircrack-ng](https://linux.die.net/man/1/aircrack-ng)** (1)***  
*****[aireplay-ng](https://linux.die.net/man/1/aireplay-ng)** (1)***  
*****[airodump-ng](https://linux.die.net/man/1/airodump-ng)** (1)***  
*****[airtun-ng](https://linux.die.net/man/1/airtun-ng)** (1)***  
*****[kstats](https://linux.die.net/man/1/kstats)** (1)***  
*****[makeivs](https://linux.die.net/man/1/makeivs)** (1)***