---
title: "touch(1): change file timestamps - Linux man page"
source: "https://linux.die.net/man/1/touch"
---

# touch(1) - Linux man page

## Name

touch - change file timestamps

## Synopsis

**touch** [ *OPTION* ]... *FILE* ...

## Description

Update the access and modification times of each FILE to the current time.

A FILE argument that does not exist is created empty, unless **-c** or **-h** is supplied.

A FILE argument string of - is handled specially and causes touch to change the times of the file associated with standard output.

Mandatory arguments to long options are mandatory for short options too.

**-a**
: change only the access time

**-c** , **--no-create**
: do not create any files

**-d** , **--date** = *STRING*
: parse STRING and use it instead of current time

**-f**
: (ignored)

**-h** , **--no-dereference**
: affect each symbolic link instead of any referenced file (useful only on systems that can change the timestamps of a symlink)

**-m**
: change only the modification time

**-r** , **--reference** = *FILE*
: use this file's times instead of current time

**-t** STAMP
: use [[CC]YY]MMDDhhmm[.ss] instead of current time

**--time** = *WORD*
: change the specified time: WORD is access, atime, or use: equivalent to **-a** WORD is modify or mtime: equivalent to **-m**

**--help**
: display this help and exit

**--version**
: output version information and exit

Note that the **-d** and **-t** options accept different time-date formats.

## Date String

The --date=STRING is a mostly free format human readable date string such as "Sun, 29 Feb 2004 16:21:42 -0800" or "2004-02-29 16:21:42" or even "next Thursday". A date string may contain items indicating calendar date, time of day, time zone, day of week, relative time, relative date, and numbers. An empty string indicates the beginning of the day. The date string format is more complex than is easily documented here but is fully described in the info documentation.

## Author

Written by Paul Rubin, Arnold Robbins, Jim Kingdon, David MacKenzie, and Randy Smith.

## Reporting Bugs

Report touch bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report touch translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

The full documentation for **touch** is maintained as a Texinfo manual. If the **info** and **touch** programs are properly installed at your site, the command

**info coreutils aqtouch invocationaq**

should give you access to the complete manual.

## Referenced By

**[batch](https://linux.die.net/man/1/batch)** (1), **[dnscache](https://linux.die.net/man/8/dnscache)** (8), **[fetchmail](https://linux.die.net/man/1/fetchmail)** (1), **[guestfish](https://linux.die.net/man/1/guestfish)** (1), **[guestfs](https://linux.die.net/man/3/guestfs)** (3), **[last](https://linux.die.net/man/1/last)** (1), **[perlfaq5](https://linux.die.net/man/1/perlfaq5)** (1), **[perlfunc](https://linux.die.net/man/1/perlfunc)** (1), **[qselect-torque](https://linux.die.net/man/1/qselect-torque)** (1), **[vmtouch](https://linux.die.net/man/8/vmtouch)** (8), **[xcscope](https://linux.die.net/man/1/xcscope)** (1), **[xsane](https://linux.die.net/man/1/xsane)** (1), **[znew](https://linux.die.net/man/1/znew)** (1)