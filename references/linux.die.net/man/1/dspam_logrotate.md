---
title: "dspam_logrotate(1): Rotate DSPAM logfiles - Linux man page"
source: "https://linux.die.net/man/1/dspam_logrotate"
---

# dspam_logrotate(1) - Linux man page

## Name

dspam_logrotate - Rotate DSPAM logfiles

## Synopsis

**dspam_logrotate -a age** [-v] [[ **-l** [ *logfile* ]]|[ **-d** [ *dir* ]]]

## Description

**dspam_logrotate** can be used to rotate DSPAM system log and/or the user logs.

## Options

**-a age**

All log entries older than 'age' days will be removed.

**-v**

Print verbose output.
**-l** *logfile*
: A list of one or more files to process.

**-d** *dir*

The home directory of DSPAM or the root path where user logs are located.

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

**[dspam](https://linux.die.net/man/1/dspam)** (1), **[dspam_admin](https://linux.die.net/man/1/dspam_admin)** (1), **[dspam_clean](https://linux.die.net/man/1/dspam_clean)** (1), **[dspam_crc](https://linux.die.net/man/1/dspam_crc)** (1), **[dspam_dump](https://linux.die.net/man/1/dspam_dump)** (1), **[dspam_merge](https://linux.die.net/man/1/dspam_merge)** (1), **[dspam_stats](https://linux.die.net/man/1/dspam_stats)** (1), **[dspam_train](https://linux.die.net/man/1/dspam_train)** (1)

## Referenced By

**[libdspam](https://linux.die.net/man/3/libdspam)** (3)