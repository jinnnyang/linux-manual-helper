---
title: makeivs(1) - Linux man page
source: "https://linux.die.net/man/1/makeivs"
---

# makeivs(1) - Linux man page

## Name

makeivs - generate a dummy IVS dump file with a specific WEP key

## Synopsis

**makeivs** <ivs file> <104-bit key>

## Description

**makeivs** is a tool designed to generate an IVS dump file with an inputed WEP key. The aim of is tools is to provide a way to create dumps with a known encryption key for tests.

## Example

**makeivs** makeivs out.ivs 123456789ABCDEF123456789AB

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

## Referenced By

**[ivstools](https://linux.die.net/man/1/ivstools)** (1), **[kstats](https://linux.die.net/man/1/kstats)** (1)