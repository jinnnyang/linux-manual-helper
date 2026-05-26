---
title: "tapelist(5): list of Amanda volumes in use - Linux man page"
source: "https://linux.die.net/man/5/tapelist"
---

# tapelist(5) - Linux man page

## Name

tapelist - The list of *Amanda* volumes in use

## Description

The *tapelist* file contains the list of tapes in active use. This file is not ordinarily ordinarily edited or examined manually. Its format may change, or it may be removed altogether, in future versions of *Amanda* . It contains lines of the form:

```
YYYYMMDD label flags [#comment]
```

Where *YYYYMMDD* is the date the tape was written, *label* is a label for the tape as written by **amlabel** and *flags* is one of "reuse" or "no-reuse" and tells *Amanda* whether the tape may be reused. A non-reusable tape will not be overwritten, even if it is older than **dumpcycle** dumps. See the **reuse** options of **[amadmin](https://linux.die.net/man/8/amadmin)** (8). The optional comment is prefixed with a '#' and continues to the end of the line. Amanda will maintain this comment until the tape is overwritten. Note that comments are not allowed on blank lines.

**Amdump** and **amflush** will by default refuse to write to an unlabeled tape, or to a labeled tape that is considered active or marked "no-reuse". There must be more tapes in active rotation (see the **tapecycle** option) than there are runs in the backup cycle (see the **dumpcycle** option) to prevent overwriting a backup image that would be needed to do a full recovery.

## Authors

**James da Silva** <[jds@amanda.org](mailto:jds@amanda.org)>

**Stefan G. Weichinger** <[sgw@amanda.org](mailto:sgw@amanda.org)>

**Dustin J. Mitchell** <[dustin@zmanda.com](mailto:dustin@zmanda.com)>

: Zmanda, Inc. ([http://www.zmanda.com](http://www.zmanda.com/))

## Referenced By

**[amanda](https://linux.die.net/man/8/amanda)** (8), **[amanda.conf](https://linux.die.net/man/5/amanda.conf)** (5), **[amcheck](https://linux.die.net/man/8/amcheck)** (8), **[amcheckdb](https://linux.die.net/man/8/amcheckdb)** (8), **[amflush](https://linux.die.net/man/8/amflush)** (8), **[amlabel](https://linux.die.net/man/8/amlabel)** (8), **[amrmtape](https://linux.die.net/man/8/amrmtape)** (8)