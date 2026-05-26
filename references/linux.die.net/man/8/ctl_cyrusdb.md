---
title: ctl_cyrusdb(8) - Linux man page
source: "https://linux.die.net/man/8/ctl_cyrusdb"
---

# ctl_cyrusdb(8) - Linux man page

*

## Name

ctl_cyrusdb - perform operations common to all Cyrus databases

## Synopsis

**ctl_cyrusdb** [ **-C** *config-file* ] **-r** [ **-x** ]  
**ctl_cyrusdb** [ **-C** *config-file* ] **-c**

## Description

*Ctl_cyrusdb* is used to perform various administrative operations on the Cyrus databases.

*Ctl_cyrusdb* reads its configuration options out of the ***[imapd.conf](https://linux.die.net/man/5/imapd.conf)** (5)* file unless specified otherwise by **-C** . The *configdirectory* option is used to determine the default location of the Cyrus databases.

## Options

**-C** *config-file*
: Read configuration options from *config-file* .

**-r**
: Recover the databases after an application or system failure. Also performs database cleanup like removing mailbox reservations (and any associated mailbox files).

**-x**
: Used with -r to recover the database only. (Prevents database cleanup).

**-c**
: Checkpoint and archive the databases. Changes to the database which are part of committed transactions are written to disk. Also, a *hot* backup of the databases is made and inactive log files are removed.

## Files

**/etc/imapd.conf**

## See Also

*****[imapd.conf](https://linux.die.net/man/5/imapd.conf)** (5)*** , *****[cyrus-master](https://linux.die.net/man/8/cyrus-master)** (8)***

## Referenced By

**[cyrus.conf](https://linux.die.net/man/5/cyrus.conf)** (5)