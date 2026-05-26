---
title: strongswan__updown(8) - Linux man page
source: "https://linux.die.net/man/8/strongswan__updown"
---

# strongswan__updown(8) - Linux man page

## Name

ipsec _updown - route and firewall manipulation script

## Synopsis

*_updown* is invoked by pluto when it has brought up a new connection. This script is used to insert the appropriate routing entries for IPsec operation. It can also be used to insert and delete dynamic iptables firewall rules. The interface to the script is documented in the pluto man page.

## See Also

***[ipsec](https://linux.die.net/man/8/ipsec)** (8)* , ***[ipsec_pluto](https://linux.die.net/man/8/ipsec_pluto)** (8)* .

## History

Man page written for the Linux FreeS/WAN project <[http://www.freeswan.org/](http://www.freeswan.org/)> by Michael Richardson. Original program written by Henry Spencer. Extended for the Linux strongSwan project <[http://www.strongswan.org/](http://www.strongswan.org/)> by Andreas Steffen.