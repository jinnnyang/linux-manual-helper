---
title: "hsen(1): hosts3d sensor - Linux man page"
source: "https://linux.die.net/man/1/hsen"
---

# hsen(1) - Linux man page

## Name

hsen - hosts3d sensor

## Synopsis

**hsen *id interface/file* [ *destination* ] [** -p]

## Description

**hsen** is a packet capture daemon which reads and sends packet header information to Hosts3D, locally or remotely. hsen also equates hostname to IP by reading DNS packets (UDP type A class IN standard query response). Multiple sensors can send information to multiple computers running Hosts3D on the same subnet via broadcast.

*id*
: Identify packets from a specific hsen when multiple exist (1-255).

*interface*
: Listen on interface (eth0, eth1, ppp0, wlan0, etc.); or

*file*
: Read packets from pcap file. Standard input is used if file is "-".

*destination*
: Hosts3D IP or broadcast address (default localhost).

**-p**
: Enable promiscuous mode (default disable).

## Notes

Firewall configuration: hsen talks to Hosts3D via UDP port 10111. If hsen is running and Hosts3D is not, ICMP Port Unreachable (UDP port 10111) may be generated. To capture packets from some interfaces, or in promiscuous mode, you may have to start hsen as root (sudo). hsen logs to syslog, check when troubleshooting. Support only for IPv4. IP headers with options are ignored. Support for packets with optionless GRE or VLAN 802.1Q encapsulation.

## See Also

***[hosts3d](https://linux.die.net/man/1/hosts3d)** (1)*

## Author

Written by Del Castle.

## Reporting Bugs

Report bugs to <[hosts3d@gmail.com](mailto:hosts3d@gmail.com)>.

## Copyright

Copyright © 2006-2010 Del Castle  
This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.  
This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.