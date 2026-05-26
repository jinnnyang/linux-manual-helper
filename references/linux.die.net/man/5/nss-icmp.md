---
title: nss-icmp.conf(5) - Linux man page
source: "https://linux.die.net/man/5/nss-icmp.conf"
---

# nss-icmp.conf(5) - Linux man page

## Name

nss-icmp.conf - Configuration file for the nss-icmp nameswitch module

## Description

**/etc/nss-icmp.conf** is an ASCII file which controls certain operating parameters for the ***[nss-icmp](https://linux.die.net/man/7/nss-icmp)** (7)* nameswitch module. Each line in the file takes the form of a key-value pair, seperated by whitespace. Some keys may not have a value. Lines beginning with a hash sign (#) are interpreted as comments, and thus ignored.

Valid entries are:

**timeout** *milliseconds*
: Instructs **nss-icmp** to pass the -t option to ***[idnlookup](https://linux.die.net/man/1/idnlookup)** (1)* , which changes the default time-out for nonresponsive hosts to the specified number of milliseconds.

**ttlnotfount** *seconds*
: Specifies the TTL (Time-to-Live) value to use when caching a non-responsive host. In other word, if a host is found to be non-responsive (i.e. times out), the same address will not retried again until the specified time has passed, as to prevent annoying time-outs.

**nocache**
: If this directive is present, **nss-icmp** will not use its cache. Since this makes reverse hostname lookups slower, especially in the case of non-responsive hosts, the use of this directive is generally not recommended, but may be useful in certain debugging situtations.

## Author

Fredrik Tolf <[fredrik@dolda2000.com](mailto:fredrik@dolda2000.com)>

## See Also

***[nss-icmp](https://linux.die.net/man/7/nss-icmp)** (7)* , ***[idnlookup](https://linux.die.net/man/1/idnlookup)** (1)* , *RFC 1788*