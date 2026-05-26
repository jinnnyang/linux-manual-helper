---
title: ivstools(1) - Linux man page
source: "https://linux.die.net/man/1/ivstools"
---

# ivstools(1) - Linux man page

## Name

ivstools - extract ivs from a pcap file or merges several ivs files into one

## Synopsis

**ivstools** --convert <pcap file> <ivs output file> **ivstools** --merge <ivs file 1> <ivs file 2> .. <output file>

## Description

**ivstools** is a tool designed to extract ivs (initialization vectors) from a pcap dump to an ivs file and it can also merge several ivs (initialization vectors) files into one..

## Example

**ivstools** --convert wep_dump.cap out.ivs **ivstools** --merge myivs1.ivs myivs2.ivs myivs3.ivs allivs.ivs

## Author

This manual page was written by Adam Cecile <[gandalf@le-vert.net](mailto:gandalf@le-vert.net)> for the Debian system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.

## See Also

*****[airmon-ng](https://linux.die.net/man/1/airmon-ng)** (1)***  
*****[airdecap-ng](https://linux.die.net/man/1/airdecap-ng)** (1)***  
*****[aircrack-ng](https://linux.die.net/man/1/aircrack-ng)** (1)***  
*****[aireplay-ng](https://linux.die.net/man/1/aireplay-ng)** (1)***  
*****[airodump-ng](https://linux.die.net/man/1/airodump-ng)** (1)***  
*****[airtun-ng](https://linux.die.net/man/1/airtun-ng)** (1)***  
*****[packetforge-ng](https://linux.die.net/man/1/packetforge-ng)** (1)***  
*****[kstats](https://linux.die.net/man/1/kstats)** (1)***  
*****[makeivs](https://linux.die.net/man/1/makeivs)** (1)***