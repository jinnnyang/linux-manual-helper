---
title: "nsd-patch(8): NSD zone patcher - Linux man page"
source: "https://linux.die.net/man/8/nsd-patch"
---

# nsd-patch(8) - Linux man page

## Name

**nsd-patch** - NSD zone patcher version 3.2.15.

## Synopsis

**nsd-patch** [ **-c** *configfile* ] [ **-f** ] [ **-h** ] [ **-l** ] [ **-o** *dbfile* ] [ **-s** ] [ **-x** *difffile* ]

## Description

**Nsd-patch** is the zone patcher for ***[nsd](https://linux.die.net/man/8/nsd)** (8)* . It reads in the nsd database (nsd.db) and difffile (ixfr.db), and overwrites the zone text files if they have been updated. Running this regularly ensures that the difffile does not grow infinitely.

## Options

**-c *configfile***
: Read specified configfile instead of the default */etc/nsd/nsd.conf* .

**-f**
: Forces writing zone files. Also zones that have not changed are written back to their zone files.

**-h**
: Print usage help information and exit.

**-l**
: List the journal entries from the difffile. Does not write to zone files.

**-o *dbfile***
: Store the output directly to dbfile.

**-s**
: Skip writing zone files. No zones are written back to their zone files.

**-x *difffile***
: Read specified difffile. Overrides the config file setting.

## Files

/var/lib/nsd/nsd.db
: default **NSD** database

/etc/nsd/nsd.conf
: default **NSD** configuration file

## See Also

***[nsd](https://linux.die.net/man/8/nsd)** (8)* , ***[nsdc](https://linux.die.net/man/8/nsdc)** (8)* , ***[nsd.conf](https://linux.die.net/man/5/nsd.conf)** (5)* , ***[nsd-checkconf](https://linux.die.net/man/8/nsd-checkconf)** (8)* , ***[nsd-notify](https://linux.die.net/man/8/nsd-notify)** (8)* , ***[nsd-xfer](https://linux.die.net/man/8/nsd-xfer)** (8)* , ***[zonec](https://linux.die.net/man/8/zonec)** (8)*

## Authors

**NSD** was written by NLnet Labs and RIPE NCC joint team. Please see CREDITS file in the distribution for further details.