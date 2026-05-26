---
title: kstats(1) - Linux man page
source: "https://linux.die.net/man/1/kstats"
---

# kstats(1) - Linux man page

## Name

kstats - show statistical FMS algorithm votes for an ivs dump and a specified WEP key

## Synopsis

**kstats** <ivs file> <104-bit key>

## Description

**kstats** is a tool designed to show the FMS algorithm votes for an ivs dump (intialization vectors) with a specified WEP key. The ivs dump can be get by using the combinaison of both ***airodump** (1)* and ***[ivstools](https://linux.die.net/man/1/ivstools)** (1)* .

## Example

**kstats** kstats out.ivs 123456789ABCDEF123456789AB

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
*****ivtools** (1)***  
*****[makeivs](https://linux.die.net/man/1/makeivs)** (1)***