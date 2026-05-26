---
title: "sync_reset(8): Account reset utility. DANGER - Linux man page"
source: "https://linux.die.net/man/8/sync_reset"
---

# sync_reset(8) - Linux man page

*

## Name

sync_reset - Account reset utility. DANGER.

## Synopsis

**sync_reset** [ **-C** *config-file* ] [ **-v** ] [ **-f** ]

## Description

*Sync_reset* is a small utility program to destroy user accounts on a system. The only safeguard which is in place is the obligary force option.

## Options

**-C** *config-file*
: Read configuration options from *config-file* .

**-v**
: Verbose mode.

**-f**
: Force operation. Without this flag *sync_reset* just bails out with an error. Principally here to try and prevent accidents with command autorepeat.

## Files

**/etc/imapd.conf**

## See Also

*****[sync_client](https://linux.die.net/man/8/sync_client)** (8)***

## Authors

David Carter ([dpc22@cam.ac.uk](mailto:dpc22@cam.ac.uk)), Ken Murchison ([ken@oceana.com](mailto:ken@oceana.com))