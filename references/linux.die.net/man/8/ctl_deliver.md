---
title: ctl_deliver(8) - Linux man page
source: "https://linux.die.net/man/8/ctl_deliver"
---

# ctl_deliver(8) - Linux man page

*

## Name

ctl_deliver - perform operations on the duplicate delivery database

## Synopsis

**ctl_deliver** [ **-C** *config-file* ] **-d** [ **-f *filename*** ]

## Description

*Ctl_deliver* is used to perform various administrative operations on the duplicate delivery database.

*Ctl_deliver* reads its configuration options out of the ***[imapd.conf](https://linux.die.net/man/5/imapd.conf)** (5)* file unless specified otherwise by **-C** .

## Options

**-C** *config-file*
: Read configuration options from *config-file* .

**-d**
: Dump the contents of the database to standard output in a portable flat-text format.

**-f *filename***
: Use the database specified by *filename* instead of the default ( *configdirectory **/deliver.db*** ).

## Files

**/etc/imapd.conf**

## See Also

*****[imapd.conf](https://linux.die.net/man/5/imapd.conf)** (5)*** , *****[cyrus-master](https://linux.die.net/man/8/cyrus-master)** (8)***

## Referenced By

**[cyrus.conf](https://linux.die.net/man/5/cyrus.conf)** (5)