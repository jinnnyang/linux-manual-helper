---
title: nice(1) - Linux man page
source: "https://linux.die.net/man/1/nice"
---

# nice(1) - Linux man page

## Name

nice - run a program with modified scheduling priority

## Synopsis

**nice** [ *OPTION* ] [ *COMMAND* [ *ARG* ]...]

## Description

Run COMMAND with an adjusted niceness, which affects process scheduling. With no COMMAND, print the current niceness. Nicenesses range from **-20** (most favorable scheduling) to 19 (least favorable).

**-n** , **--adjustment** = *N*
: add integer N to the niceness (default 10)

**--help**
: display this help and exit

**--version**
: output version information and exit

NOTE: your shell may have its own version of nice, which usually supersedes the version described here. Please refer to your shell's documentation for details about the options it supports.

## Author

Written by David MacKenzie.

## Reporting Bugs

Report nice bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report nice translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

***[nice](https://linux.die.net/man/2/nice)** (2)*

The full documentation for **nice** is maintained as a Texinfo manual. If the **info** and **nice** programs are properly installed at your site, the command

**info coreutils aqnice invocationaq**

should give you access to the complete manual.

## Referenced By

**[batch](https://linux.die.net/man/1/batch)** (1), **[chrt](https://linux.die.net/man/1/chrt)** (1), **[init](https://linux.die.net/man/5/init)** (5), **[inn.conf](https://linux.die.net/man/5/inn.conf)** (5), **[setpriority](https://linux.die.net/man/2/setpriority)** (2), **[skill](https://linux.die.net/man/1/skill)** (1), **[taskset](https://linux.die.net/man/1/taskset)** (1), **[tvtime-configure](https://linux.die.net/man/1/tvtime-configure)** (1), **[unzip](https://linux.die.net/man/1/unzip)** (1), **[xscreensaver](https://linux.die.net/man/1/xscreensaver)** (1), **[zipinfo](https://linux.die.net/man/1/zipinfo)** (1)