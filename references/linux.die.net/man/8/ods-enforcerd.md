---
title: ods-enforcerd(8) - Linux man page
source: "https://linux.die.net/man/8/ods-enforcerd"
---

# ods-enforcerd(8) - Linux man page

## Name

**ods-enforcerd** - OpenDNSSEC Policy Enforcer daemon

## Synopsis

**ods-enforcerd** [ **-c** *FILE]* [ **-d** ] [ **-1** ] [ **-P** *PIDFILE* ] [ **-v** ] [ **-h** ]

## Description

ods-enforcerd is part of the OpenDNSSEC software. It will enforce any policies that you have set up for zones under the control of OpenDNSSEC (including the generation of keys if configured to). For more information, go to ***[http://www.opendnssec.org](http://www.opendnssec.org/)*** and visit the Documentation page.

Invoked with no arguments, ods-enforcerd will read the default configuration file /etc/opendnssec/conf.xml and act according to its contents.

## Options

**-c *FILE***
: Use alternate conf.xml.

**-d**
: Run in debug mode.

**-1**
: Run once, then exit.

**-P *PIDFILE***
: Use alternate process-id file.

**-v**
: Print the version, then exit.

**-h**
: Show help, then exit.

## Signals

The ods-enforcerd can be controlled using the ods-control utility. Signals may also be used.
SIGHUP
: ods-enforcerd runs on a schedule defined in conf.xml; this signal will interrupt that and force the daemon to wake up.

SIGINT, SIGTERM
: Force the daemon to stop (if it is running it will finish what it is doing first).

## Configuration

The configuration of ods-enforcerd is contained in the conf.xml file; the options available are described in the OpenDNSSEC documentation.

## Diagnostics

will log all the problems via the standard ***syslog** (8) daemon* facility.

## Files

/etc/opendnssec/conf.xml
: default configuration file.

/var/run/opendnssec/zone_fetcher.pid
: default process-id file.

## See Also

***[ods-control](https://linux.die.net/man/8/ods-control)** (8)* , ***[ods-hsmspeed](https://linux.die.net/man/1/ods-hsmspeed)** (1)* , ***[ods-hsmutil](https://linux.die.net/man/1/ods-hsmutil)** (1)* , ***[ods-kaspcheck](https://linux.die.net/man/1/ods-kaspcheck)** (1)* , ***[ods-ksmutil](https://linux.die.net/man/1/ods-ksmutil)** (1)* , ***[ods-signer](https://linux.die.net/man/8/ods-signer)** (8)* , ***[ods-signerd](https://linux.die.net/man/8/ods-signerd)** (8)* , ***[ods-timing](https://linux.die.net/man/5/ods-timing)** (5)* , ***[opendnssec](https://linux.die.net/man/7/opendnssec)** (7)* , ***[http://www.opendnssec.org/](http://www.opendnssec.org/)***

## Authors

**ods-enforcerd** was written by John Dickinson and Nominet as part of the OpenDNSSEC project.