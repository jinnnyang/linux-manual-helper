---
title: "ods-control(8): OpenDNSSEC control utility - Linux man page"
source: "https://linux.die.net/man/8/ods-control"
---

# ods-control(8) - Linux man page

## Name

**ods-control** - OpenDNSSEC control utility

## Synopsis

**ods-control ksm ...**  
**ods-control hsm ...**  
**ods-control signer ...**  
**ods-control start**  
**ods-control stop**  
**ods-control enforcer start**  
**ods-control enforcer stop**  
**ods-control enforcer notify**

## Description

ods-control is a helper utility which gives a combined interface for different command utilities within OpenDNSSEC. It can also start and stop OpenDNSSEC by controlling the two daemons.

## Options

**ksm**
: The remainder of the command line will be sent to the ods-ksmutil utility

**hsm**
: The remainder of the command line will be sent to the ods-hsmutil utility

**signer**
: The remainder of the command line will be sent to the ods-signer utility

**start**
: Will start the two daemons of OpenDNSSEC, ods-enforcerd and ods-signerd

**stop**
: Will stop the two daemons of OpenDNSSEC, ods-enforcerd and ods-signerd

**enforcer start**
: Start the ods-enforcerd daemon without touching the ods-signerd and return non-zero on problems

**enforcer stop**
: Stop the ods-enforcerd daemon without touching the ods-signerd and return non-zero on problems

**enforcer notify**
: Notify the enforcer that its database has been updated and may need further processing by the KASP Enforcer.

## See Also

***[ods-enforcerd](https://linux.die.net/man/8/ods-enforcerd)** (8)* , ***[ods-hsmspeed](https://linux.die.net/man/1/ods-hsmspeed)** (1)* , ***[ods-hsmutil](https://linux.die.net/man/1/ods-hsmutil)** (1)* , ***[ods-kaspcheck](https://linux.die.net/man/1/ods-kaspcheck)** (1)* , ***[ods-ksmutil](https://linux.die.net/man/1/ods-ksmutil)** (1)* , ***[ods-signer](https://linux.die.net/man/8/ods-signer)** (8)* , ***[ods-signerd](https://linux.die.net/man/8/ods-signerd)** (8)* , ***[ods-timing](https://linux.die.net/man/5/ods-timing)** (5)* , ***[opendnssec](https://linux.die.net/man/7/opendnssec)** (7)* , ***[http://www.opendnssec.org/](http://www.opendnssec.org/)***

## Authors

**ods-control** was written by Jakob Schlyter as part of the OpenDNSSEC project.