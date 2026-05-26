---
title: "ods-signerd(8): OpenDNSSEC Signer Engine daemon - Linux man page"
source: "https://linux.die.net/man/8/ods-signerd"
---

# ods-signerd(8) - Linux man page

## Name

**ods-signerd** - OpenDNSSEC Signer Engine daemon

## Synopsis

**ods-signerd** [ **-1** ] [ **-c** *FILE* ] [ **-d** ] [ **-h** ] [ **-i** ] [ **-v** ] [ **-V** ]

## Description

ods-signerd is part of the OpenDNSSEC software. It will keep your DNS zones continuous signed. For more information, go to ***[http://www.opendnssec.org](http://www.opendnssec.org/)*** and visit the Documentation page.

## Options

**-1**
: Run signer engine once, then exit (for debugging purposes).

**-c *FILE***
: Read configuration from file, instead of using the default.

**-d**
: Run daemon in foreground.

**-h**
: Show this help.

**-i**
: Print configuration and exit (for debugging purposes).

**-v**
: Increase verbosity.

**-V**
: Show version and exit.

## Diagnostics

will log all the problems via standard ***syslog** (8)* .

## See Also

***[ods-control](https://linux.die.net/man/8/ods-control)** (8)* , ***[ods-enforcerd](https://linux.die.net/man/8/ods-enforcerd)** (8)* , ***[ods-hsmspeed](https://linux.die.net/man/1/ods-hsmspeed)** (1)* , ***[ods-hsmutil](https://linux.die.net/man/1/ods-hsmutil)** (1)* , ***[ods-kaspcheck](https://linux.die.net/man/1/ods-kaspcheck)** (1)* , ***[ods-ksmutil](https://linux.die.net/man/1/ods-ksmutil)** (1)* , ***[ods-signer](https://linux.die.net/man/8/ods-signer)** (8)* , ***[ods-timing](https://linux.die.net/man/5/ods-timing)** (5)* , ***[opendnssec](https://linux.die.net/man/7/opendnssec)** (7)* , ***[http://www.opendnssec.org/](http://www.opendnssec.org/)***

## Authors

**ods-signerd** was written by NLnet Labs as part of the OpenDNSSEC project.