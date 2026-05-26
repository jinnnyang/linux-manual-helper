---
title: "mkfifo(1): make FIFOs - Linux man page"
source: "https://linux.die.net/man/1/mkfifo"
---

# mkfifo(1) - Linux man page

## Name

mkfifo - make FIFOs (named pipes)

## Synopsis

**mkfifo** [ *OPTION* ]... *NAME* ...

## Description

Create named pipes (FIFOs) with the given NAMEs.

Mandatory arguments to long options are mandatory for short options too.

**-m** , **--mode** = *MODE*
: set file permission bits to MODE, not a=rw - umask

**-Z** , **--context** = *CTX*
: set the SELinux security context of each NAME to CTX

**--help**
: display this help and exit

**--version**
: output version information and exit

## Author

Written by David MacKenzie.

## Reporting Bugs

Report mkfifo bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report mkfifo translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

***[mkfifo](https://linux.die.net/man/3/mkfifo)** (3)*

The full documentation for **mkfifo** is maintained as a Texinfo manual. If the **info** and **mkfifo** programs are properly installed at your site, the command

**info coreutils aqmkfifo invocationaq**

should give you access to the complete manual.

## Referenced By

**[fifo](https://linux.die.net/man/4/fifo)** (4), **[fifo](https://linux.die.net/man/7/fifo)** (7), **[perlipc](https://linux.die.net/man/1/perlipc)** (1), **[rsyslog.conf](https://linux.die.net/man/5/rsyslog.conf)** (5), **[syslog.conf](https://linux.die.net/man/5/syslog.conf)** (5), **[tpipe](https://linux.die.net/man/1/tpipe)** (1)