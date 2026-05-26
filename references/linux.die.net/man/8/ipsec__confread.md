---
title: ipsec__confread(8) - Linux man page
source: "https://linux.die.net/man/8/ipsec__confread"
---

# ipsec__confread(8) - Linux man page

## Name

ipsec__confread - internal routing to parse config file

## Description

*_confread* is an internal script used for parsing /etc/ipsec.conf into a canonical format.

## Obsolete

*_confread* is going to be obsoleted in the next major release of Openswan in favour of the *addcon* code. The new code will load all the connections much faster then the current scripts that can takes minutes to load a few hunderd conns, and requires awk and sed commands not always available in their full versions, such as with busybox on embedded platforms. The old alternative to this called *starter* will also be removed as obsolete for the new *addcon* code.

## See Also

**[ipsec](https://linux.die.net/man/8/ipsec)** (8), **ipsec_conf** (8)

## History

Man page written for the Linux FreeS/WAN project < **[http://www.freeswan.org/](http://www.freeswan.org/)** > by Michael Richardson. Program written by Henry Spencer.

## Referenced By

**[ipsec__include](https://linux.die.net/man/8/ipsec__include)** (8)