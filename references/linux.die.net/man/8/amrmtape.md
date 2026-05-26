---
title: "amrmtape(8): remove tape from Amanda database - Linux man page"
source: "https://linux.die.net/man/8/amrmtape"
---

# amrmtape(8) - Linux man page

## Name

amrmtape - remove a tape from the *Amanda* database

## Synopsis

**amrmtape** [-n] [-v] [-q] [-d] *config label*

## Description

**Amrmtape** invalidates the contents of an existing backup tape in the configuration database. This is meant as a recovery mechanism when a good backup is damaged either by faulty hardware or user error, e.g. the tape is eaten by the drive or is overwritten.

See the **[amanda](https://linux.die.net/man/8/amanda)** (8) man page for more details about *Amanda* .

## Options

**-n**

: Generate new **[tapelist](https://linux.die.net/man/5/tapelist)** (5) and database files with *label* removed, but leave them in /tmp and do not update the original copies.

**-v**
: List backups of hosts and disks that are being discarded. Enabled by default.

**-q**
: Opposite of **-v** .

**-d**
: Run in debugging mode so all executed commands are shown.

## Example

Remove tape labeled *DAILY034* from the *DailySet1* configuration.

```
# amrmtape DailySet1 DAILY034
```

## See Also

**[amadmin](https://linux.die.net/man/8/amadmin)** (8), **[amanda](https://linux.die.net/man/8/amanda)** (8), : [http://wiki.zmanda.com](http://wiki.zmanda.com/)

## Authors

**Adrian T. Filipi-Martin** <[atf3r@cs.virginia.edu](mailto:atf3r@cs.virginia.edu)>

**Stefan G. Weichinger** <[sgw@amanda.org](mailto:sgw@amanda.org)>

## Referenced By

**[amcheckdb](https://linux.die.net/man/8/amcheckdb)** (8)