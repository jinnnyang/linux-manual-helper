---
title: unbound(8) - Linux man page
source: "https://linux.die.net/man/8/unbound"
---

# unbound(8) - Linux man page

## Name

**unbound** - Unbound DNS validating resolver 1.4.19.

## Synopsis

**unbound** [ **-h** ] [ **-d** ] [ **-v** ] [ **-c** *cfgfile* ]

## Description

**Unbound** is an implementation of a DNS resolver, that does caching and DNSSEC validation.

The available options are:

**-h**
: Show the version and commandline option help.

**-c *cfgfile***
: Set the config file with settings for unbound to read instead of reading the file at the default location, /etc/unbound/unbound.conf. The syntax is described in ***[unbound.conf](https://linux.die.net/man/5/unbound.conf)** (5)* .

**-d**
: Debug flag, do not fork into the background, but stay attached to the console. This flag will also delay writing to the logfile until the thread-spawn time. So that most config and setup errors appear on stderr.

**-v**
: Increase verbosity. If given multiple times, more information is logged. This is in addition to the verbosity (if any) from the config file.

## See Also

***[unbound.conf](https://linux.die.net/man/5/unbound.conf)** (5)* , ***[unbound-checkconf](https://linux.die.net/man/8/unbound-checkconf)** (8)* .

## Authors

**Unbound** developers are mentioned in the CREDITS file in the distribution.

## Referenced By

**[dnssec-trigger](https://linux.die.net/man/8/dnssec-trigger)** (8), **[libunbound](https://linux.die.net/man/3/libunbound)** (3), **[unbound-anchor](https://linux.die.net/man/8/unbound-anchor)** (8), **[unbound-control](https://linux.die.net/man/8/unbound-control)** (8), **[unbound-host](https://linux.die.net/man/1/unbound-host)** (1)