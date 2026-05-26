---
title: dnsspoof(8) - Linux man page
source: "https://linux.die.net/man/8/dnsspoof"
---

# dnsspoof(8) - Linux man page

## Name

dnsspoof - forge replies to DNS address / pointer queries

## Synopsis

**dnsspoof** [ **-i** *interface* ] [ **-f** *hostsfile* ] [ *expression* ]

## Description

**dnsspoof** forges replies to arbitrary DNS address / pointer queries on the LAN. This is useful in bypassing hostname-based access controls, or in implementing a variety of man-in-the-middle attacks.

## Options

**-i** *interface*

: Specify the interface to use.

**-f** *hostsfile*
: Specify the pathname of a file in **[hosts](https://linux.die.net/man/5/hosts)** (5) format. Only one hostname allowed per line (no aliases), although hostnames may contain wildcards (such as **.doubleclick.net* ).

*expression*
: Specify a **[tcpdump](https://linux.die.net/man/8/tcpdump)** (8) filter expression to select traffic to sniff.

If no *hostsfile* is specified, replies will be forged for all address queries on the LAN with an answer of the local machine's IP address.

## Files

*/etc/dsniff/dnsspoof.hosts*

: Sample hosts file.

## See Also

**[dsniff](https://linux.die.net/man/8/dsniff)** (8), **[hosts](https://linux.die.net/man/5/hosts)** (5)

## Author

```
Dug Song <dugsong@monkey.org>
```

## Referenced By

**[sshmitm](https://linux.die.net/man/8/sshmitm)** (8), **[webmitm](https://linux.die.net/man/8/webmitm)** (8)