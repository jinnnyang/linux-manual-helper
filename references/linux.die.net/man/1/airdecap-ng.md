---
title: airdecap-ng(1) - Linux man page
source: "https://linux.die.net/man/1/airdecap-ng"
---

# airdecap-ng(1) - Linux man page

## Name

airdecap-ng - decrypt a WEP/WPA crypted pcap file

## Synopsis

**airdecap-ng** [options] <pcap file>

## Description

**airdecap-ng** decrypts a WEP/WPA crypted pcap file to a uncrypted one by using the right WEP/WPA keys.

## Options

*-H,* --help
: Shows the help screen.

*-l*
: Do not remove the 802.11 header.

*-b* <bssid>
: Access point MAC address filter.

*-k* <pmk>
: WPA Pairwise Master Key in hex.

*-e* <essid>
: Target network SSID.

*-p* <pass>
: Target network WPA passphrase.

*-w* <key>
: Target network WEP key in hex.

## Examples

airdecap-ng -b 00:09:5B:10:BC:5A open-network.cap  
airdecap-ng -w 11A3E229084349BC25D97E2939 wep.cap  
airdecap-ng -e my_essid -p my_passphrase tkip.cap

## Author

This manual page was written by Adam Cecile <[gandalf@le-vert.net](mailto:gandalf@le-vert.net)> for the Debian system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.

## See Also

*****[airmon-ng](https://linux.die.net/man/1/airmon-ng)** (1)***  
*****[aircrack-ng](https://linux.die.net/man/1/aircrack-ng)** (1)***  
*****[aireplay-ng](https://linux.die.net/man/1/aireplay-ng)** (1)***  
*****[airodump-ng](https://linux.die.net/man/1/airodump-ng)** (1)***  
*****[airtun-ng](https://linux.die.net/man/1/airtun-ng)** (1)***  
*****[packetforge-ng](https://linux.die.net/man/1/packetforge-ng)** (1)***  
*****[ivstools](https://linux.die.net/man/1/ivstools)** (1)***  
*****[kstats](https://linux.die.net/man/1/kstats)** (1)***  
*****[makeivs](https://linux.die.net/man/1/makeivs)** (1)***