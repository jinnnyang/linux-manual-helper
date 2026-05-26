---
title: cleankrf(1) - Linux man page
source: "https://linux.die.net/man/1/cleankrf"
---

# cleankrf(1) - Linux man page

## Name

cleankrf - Clean a DNSSEC-Tools *keyrec* files of old data

## Synopsis

```
cleankrf [options] <keyrec-files>
```

## Description

**cleankrf** cleans old data out of a set of DNSSEC-Tools *keyrec* files. The old data are obsolete signing sets, orphaned keys, and obsolete keys.

Obsolete signing sets are set *keyrec* s unreferenced by a zone *keyrec* . Revoked signing sets are considered obsolete by **cleankrf** .

Orphaned keys are KSK and ZSK key *keyrec* s unreferenced by a set *keyrec* .

Obsolete keys are key *keyrec* s with a *keyrec_type* of **kskobs** or **zskobs** .

**cleankrf** 's exit code is the count of orphaned and obsolete *keyrec* s found.

## Options

**-count**

: Display a final count of old *keyrec* s found in the *keyrec* files. This option allows the count to be displayed even if the **-quiet** option is given.

**-list**
: The key *keyrec* s are checked for old *keyrec* s, but they are not removed from the *keyrec* file. The names of the old *keyrec* s are displayed.

**-rm**

Delete the key files, both **.key** and **.private** , from orphaned and expired *keyrec* s.
**-quiet**
: Display no output.

**-verbose**
: Display output about referenced keys and unreferenced keys.

**-Version**
: Displays the version information for **cleankrf** and the DNSSEC-Tools package.

**-help**
: Display a usage message.

## Copyright

Copyright 2004-2012 SPARTA , Inc. All rights reserved. See the COPYING file included with the DNSSEC-Tools package for details.

## Author

Wayne Morrison, [tewok@tislabs.com](mailto:tewok@tislabs.com)

## See Also

****fixkrf** (8)** , ****lskrf** (8)** , ****zonesigner** (8)**

***Net::DNS::SEC::Tools::keyrec.pm* (3)**

****file-keyrec.pm** (5)**