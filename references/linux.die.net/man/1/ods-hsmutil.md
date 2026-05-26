---
title: "ods-hsmutil(1): OpenDNSSEC HSM utility - Linux man page"
source: "https://linux.die.net/man/1/ods-hsmutil"
---

# ods-hsmutil(1) - Linux man page

## Name

**ods-hsmutil** - OpenDNSSEC HSM utility

## Synopsis

**ods-hsmutil** [ **-c** *config* ] [ **-v** ] **command** [ **options** ]

## Description

The ods-hsmutil utility is mainly used for debugging or testing. It is designed to interact directly with your HSM and can be used to manually list, create or delete keys. It can also be used to perform a set of basics HSM tests. Be careful before creating or deleting keys using ods-hsmutil, as the changes are not synchronized with the KASP Enforcer.

The repositories are configured by the user in the OpenDNSSEC configuration file. The configuration contains the name of the repository, the token label, the user PIN, and the path to its shared library.

## Commands

**login**
: If there is no PIN in conf.xml, then this command will ask for it and login. The PINs are stored in a shared memory and are accessible to the other daemons.

**logout**
: Will erase the semaphore and the shared memory containing any credentials. Authenticated processes will still be able to interact with the HSM.

**list** [ *repository* ]
: List the keys that are available in all or one *repository*

**generate** *repository* **rsa** *keysize*
: Generate a new RSA key with the given *keysize* in the *repository*

**remove** *id*
: Delete the key with the given *id*

**purge** *repository*
: Delete all keys in one *repository*

**dnskey** *id name*
: Create a DNSKEY RR for the given owner *name* based on the key with this *id*

**test** *repository*
: Perform a number of tests on a *repository*

**info**
: Show detailed information about all repositories

## Options

**-c** *config*
: 
  Path to
  
  an OpenDNSSEC configuration file
  
  (defaults to /etc/opendnssec/conf.xml)

**-h**
: Show the help screen

**-v**
: Output more information by increasing the verbosity level

## See Also

***ods-auditor** (1)* , ***[ods-control](https://linux.die.net/man/8/ods-control)** (8)* , ***[ods-enforcerd](https://linux.die.net/man/8/ods-enforcerd)** (8)* , ***[ods-hsmspeed](https://linux.die.net/man/1/ods-hsmspeed)** (1)* , ***[ods-kaspcheck](https://linux.die.net/man/1/ods-kaspcheck)** (1)* , ***[ods-ksmutil](https://linux.die.net/man/1/ods-ksmutil)** (1)* , ***[ods-signer](https://linux.die.net/man/8/ods-signer)** (8)* , ***[ods-signerd](https://linux.die.net/man/8/ods-signerd)** (8)* , ***[ods-timing](https://linux.die.net/man/5/ods-timing)** (5)* , ***[opendnssec](https://linux.die.net/man/7/opendnssec)** (7)* , ***[http://www.opendnssec.org/](http://www.opendnssec.org/)***

## Authors

**ods-hsmutil** was written by Jakob Schlyter as part of the OpenDNSSEC project.