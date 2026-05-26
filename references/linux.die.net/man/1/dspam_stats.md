---
title: "dspam_stats(1): spam statistics - Linux man page"
source: "https://linux.die.net/man/1/dspam_stats"
---

# dspam_stats(1) - Linux man page

## Name

dspam_stats - display spam statistics

## Synopsis

**dspam_stats** [ **--profile** =PROFILE][ **-HhrSst** ] [ *username* ]

## Description

**dspam_stats** displays the spam filtering statistics for one or all users on the system. Displays TP (True Positives (Spam)), TN (True Negatives (Innocent)), FP (False Positives), FN (False Negatives), SC (Spam Corpusfed) and NC (Nonspam Corpusfed).

## Options

**--profile=** *PROFILE*

: Specify a storage profile from dspam.conf. The storage profile selected will be used for all database connectivity. See dspam.conf for more information.

**-H**

Uses multi-line, human-readable output displaying the fully-qualified names for each class of totals, instead of their abbreviated terms.

**-h**

Displays help syntax

**-r**

Resets the current snapshot

**-s**

Displays stats since last snapshot (instead of since epoch)

**-S**

Displays accuracy percentages in addition to stats

**-t**

Displays a total of all statistics displayed
**[username]**
: Specifies the username to query. If no username is provided, all users will be queried.

## Exit Value

**0**

Operation was successful.

**other**

Operation resulted in an error.

## Copyright

Copyright © 2002-2012 DSPAM Project  
All rights reserved.

For more information, see [http://dspam.sourceforge.net](http://dspam.sourceforge.net/).

## See Also

**[dspam](https://linux.die.net/man/1/dspam)** (1), **[dspam_admin](https://linux.die.net/man/1/dspam_admin)** (1), **[dspam_clean](https://linux.die.net/man/1/dspam_clean)** (1), **[dspam_crc](https://linux.die.net/man/1/dspam_crc)** (1), **[dspam_dump](https://linux.die.net/man/1/dspam_dump)** (1), **[dspam_logrotate](https://linux.die.net/man/1/dspam_logrotate)** (1), **[dspam_merge](https://linux.die.net/man/1/dspam_merge)** (1), **[dspam_train](https://linux.die.net/man/1/dspam_train)** (1)

## Referenced By

**[libdspam](https://linux.die.net/man/3/libdspam)** (3)