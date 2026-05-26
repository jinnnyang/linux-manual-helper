---
title: ipsec_showpolicy(8) - Linux man page
source: "https://linux.die.net/man/8/ipsec_showpolicy"
---

# ipsec_showpolicy(8) - Linux man page

## Name

ipsec_showpolicy - dump policy of socket found as stdin

## Synopsis

**ipsec** *showpolicy*

**ipsec showpolicy** --udp *port* --sockpolicy --packetcount *num*

## Description

*showpolicy* calls the **ipsec_policy_lookup** (3) function on the file description which is its stdin.

It then dumps the resulting query in a human readable form.

With the --udp option, it opens a UDP port, and dumps policy on each packet received on that port using the IP_IPSEC_RECVREF socket option.

The --maxpacket option causes the program to exit after processing that many packets. This can be used in test cases.

This is a test program. One might run it from inetd, via:

discard stream tcp nowait nobody /usr/local/libexec/ipsec/showpolicy showpolicy

One could also run it from the command line via:

ipsec showpolicy --udp 9 --sockpolicy --maxpacket 2

## Files

/var/run/pluto/ipsecpolicy.ctl

## See Also

**[ipsec](https://linux.die.net/man/8/ipsec)** (8), **ipsec_policy_query** (3), **[ipsec_pluto](https://linux.die.net/man/8/ipsec_pluto)** (8)

## History

Written for the Linux FreeS/WAN project < **[http://www.freeswan.org/](http://www.freeswan.org/)** > by Michael Richardson