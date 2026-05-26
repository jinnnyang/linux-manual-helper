---
title: "dhclient.leases(5): DHCP client lease database - Linux man page"
source: "https://linux.die.net/man/5/dhclient.leases"
---

# dhclient.leases(5) - Linux man page

## Name

dhclient.leases - DHCP client lease database

## Description

The Internet Systems Consortium DHCP client keeps a persistent database of leases that it has acquired that are still valid. The database is a free-form ASCII file containing one valid declaration per lease. If more than one declaration appears for a given lease, the last one in the file is used. The file is written as a log, so this is not an unusual occurrance.

The format of the lease declarations is described in *****[dhclient.conf](https://linux.die.net/man/5/dhclient.conf)** (5)*** **.**

## Files

**/var/lib/dhclient/dhclient.leases**

## See Also

***[dhclient](https://linux.die.net/man/8/dhclient)** (8)* , ***[dhcp-options](https://linux.die.net/man/5/dhcp-options)** (5)* , ***[dhclient.conf](https://linux.die.net/man/5/dhclient.conf)** (5)* , ***[dhcpd](https://linux.die.net/man/8/dhcpd)** (8)* , ***[dhcpd.conf](https://linux.die.net/man/5/dhcpd.conf)** (5)* , RFC2132, RFC2131.

## Author

*****[dhclient](https://linux.die.net/man/8/dhclient)** (8)*** was written by Ted Lemon under a contract with Vixie Labs. Funding for this project was provided by Internet Systems Consortium. Information about Internet Systems Consortium can be found at ***[https://www.isc.org](https://www.isc.org/).***

## Referenced By

**[dhclient-script](https://linux.die.net/man/8/dhclient-script)** (8)