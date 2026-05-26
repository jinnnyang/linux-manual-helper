---
title: "dspam_admin(1): Alter DSPAM users preferences - Linux man page"
source: "https://linux.die.net/man/1/dspam_admin"
---

# dspam_admin(1) - Linux man page

## Name

dspam_admin - Alter DSPAM users preferences

## Synopsis

**dspam_admin** [ **--profile** =PROFILE] [ *function* ] [ *argument* ]

## Description

**dspam_admin** is used to alter DSPAM user's preferences.

## Options

Add a Preference:

: **add preference** [ *user* ] [ *attrib* ] [ *value* ]

Set/change a Preference:
: **change preference** [ *user* ] [ *attrib* ] [ *value* ]

Delete a Preference:
: **delete preference** [ *user* ] [ *attrib* ] [ *value* ]

List Preferences:
: **list preference** [ *user* ] [ *attrib* ] [ *value* ]

Aggregate Preferences:
: **aggregate preference** [ *user* ]

Use **default** as username to modify the default (uid 0) user preference.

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

**[dspam](https://linux.die.net/man/1/dspam)** (1), **[dspam_clean](https://linux.die.net/man/1/dspam_clean)** (1), **[dspam_crc](https://linux.die.net/man/1/dspam_crc)** (1), **[dspam_dump](https://linux.die.net/man/1/dspam_dump)** (1), **[dspam_logrotate](https://linux.die.net/man/1/dspam_logrotate)** (1), **[dspam_merge](https://linux.die.net/man/1/dspam_merge)** (1), **[dspam_stats](https://linux.die.net/man/1/dspam_stats)** (1), **[dspam_train](https://linux.die.net/man/1/dspam_train)** (1)

## Referenced By

**[libdspam](https://linux.die.net/man/3/libdspam)** (3)