---
title: "sleep(1): delay for specified amount of time - Linux man page"
source: "https://linux.die.net/man/1/sleep"
---

# sleep(1) - Linux man page

## Name

sleep - delay for a specified amount of time

## Synopsis

**sleep** *NUMBER* [ *SUFFIX* ]...  
**sleep** *OPTION*

## Description

Pause for NUMBER seconds. SUFFIX may be 's' for seconds (the default), 'm' for minutes, 'h' for hours or 'd' for days. Unlike most implementations that require NUMBER be an integer, here NUMBER may be an arbitrary floating point number. Given two or more arguments, pause for the amount of time specified by the sum of their values.

**--help**
: display this help and exit

**--version**
: output version information and exit

## Author

Written by Jim Meyering and Paul Eggert.

## Reporting Bugs

Report sleep bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report sleep translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

***[sleep](https://linux.die.net/man/3/sleep)** (3)*

The full documentation for **sleep** is maintained as a Texinfo manual. If the **info** and **sleep** programs are properly installed at your site, the command

**info coreutils aqsleep invocationaq**

should give you access to the complete manual.

## Referenced By

**[cglobals](https://linux.die.net/man/3/cglobals)** (3), **[chat](https://linux.die.net/man/8/chat)** (8), **[clone](https://linux.die.net/man/2/clone)** (2), **[filechan](https://linux.die.net/man/8/filechan)** (8), **[nut.conf](https://linux.die.net/man/5/nut.conf)** (5), **[perlsyn](https://linux.die.net/man/1/perlsyn)** (1), **[perlthrtut](https://linux.die.net/man/1/perlthrtut)** (1), **[perltrap](https://linux.die.net/man/1/perltrap)** (1), **[pmsleep](https://linux.die.net/man/1/pmsleep)** (1), **[pthread_getcpuclockid](https://linux.die.net/man/3/pthread_getcpuclockid)** (3), **[threads](https://linux.die.net/man/3/threads)** (3), **[topless](https://linux.die.net/man/1/topless)** (1)