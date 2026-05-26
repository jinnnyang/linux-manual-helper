---
title: amcheckdb(8) - Linux man page
source: "https://linux.die.net/man/8/amcheckdb"
---

# amcheckdb(8) - Linux man page

## Name

amcheckdb - check *Amanda* database for tape consistency

## Synopsis

**amcheckdb** *config*

## Description

**Amcheckdb** verifies that every tape mentioned in the *Amanda* database is still valid in the **[tapelist](https://linux.die.net/man/5/tapelist)** (5).

See the **[amanda](https://linux.die.net/man/8/amanda)** (8) man page for more details about *Amanda* .

## Example

This shows a normal response:

```
# amcheckdb daily
Ready.
```

This shows tape *DMP014* is still listed in the database but is no longer listed in the **[tapelist](https://linux.die.net/man/5/tapelist)** (5):

```
# amcheckdb daily
Tape DMP014 missing in /usr/local/etc/amanda//daily/tapelist
Ready.
```

## See Also

**[amadmin](https://linux.die.net/man/8/amadmin)** (8), **[amrmtape](https://linux.die.net/man/8/amrmtape)** (8), **[amanda](https://linux.die.net/man/8/amanda)** (8), : [http://wiki.zmanda.com](http://wiki.zmanda.com/)

## Authors

**Adrian T. Filipi-Martin** <[atf3r@cs.virginia.edu](mailto:atf3r@cs.virginia.edu)>

**Stefan G. Weichinger** <[sgw@amanda.org](mailto:sgw@amanda.org)>