---
title: ipsec__startnetkey(8) - Linux man page
source: "https://linux.die.net/man/8/ipsec__startnetkey"
---

# ipsec__startnetkey(8) - Linux man page

## Name

ipsec__startnetkey - internal script to bring up kernel components for netkey (xfrm)

## Description

*_startnetkey* brings up the Openswan kernel component. This involves loading any required modules.

## See Also

**[ip](https://linux.die.net/man/8/ip)** (8), **[ipsec_tncfg](https://linux.die.net/man/8/ipsec_tncfg)** (8).

## Bugs

The *ip xfrm* commands are not documented in the man page. Ask linux-net people, but do not hold your breath. See *ip xfrm state help* and *ip xfrm policy help* for the magic words.

## History

Man page written for the Linux Openswan project < **[http://www.openswan.org/](http://www.openswan.org/)** > by Michael Richardson.