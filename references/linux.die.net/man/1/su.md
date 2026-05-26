---
title: "su(1): run shell with substitute user/group IDs - Linux man page"
source: "https://linux.die.net/man/1/su"
---

# su(1) - Linux man page

## Name

su - run a shell with substitute user and group IDs

## Synopsis

**su** [ *OPTION* ]... [ *-* ] [ *USER* [ *ARG* ]...]

## Description

Change the effective user id and group id to that of USER.

-, **-l** , **--login**
: make the shell a login shell

**-c** , **--command** = *COMMAND*
: pass a single COMMAND to the shell with **-c**

**--session-command** = *COMMAND*
: pass a single COMMAND to the shell with **-c** and do not create a new session

**-f** , **--fast**
: pass **-f** to the shell (for csh or tcsh)

**-m** , **--preserve-environment**
: do not reset environment variables

**-p**
: same as **-m**

**-s** , **--shell** = *SHELL*
: run SHELL if /etc/shells allows it

**--help**
: display this help and exit

**--version**
: output version information and exit

A mere - implies **-l** . If USER not given, assume root.

## Author

Written by David MacKenzie.

## Reporting Bugs

Report su bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report su translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

The full documentation for **su** is maintained as a Texinfo manual. If the **info** and **su** programs are properly installed at your site, the command

**info coreutils aqsu invocationaq**

should give you access to the complete manual.

## Referenced By

**[batch](https://linux.die.net/man/1/batch)** (1), **[beesu](https://linux.die.net/man/1/beesu)** (1), **[calife](https://linux.die.net/man/1/calife)** (1), **[calife.auth](https://linux.die.net/man/5/calife.auth)** (5), **[ccze](https://linux.die.net/man/1/ccze)** (1), **[crontab](https://linux.die.net/man/5/crontab)** (5), **[csh](https://linux.die.net/man/1/csh)** (1), **[dchroot](https://linux.die.net/man/1/dchroot)** (1), **[flock](https://linux.die.net/man/1/flock)** (1), **[gksu](https://linux.die.net/man/1/gksu)** (1), **[gksuexec](https://linux.die.net/man/1/gksuexec)** (1), **[kdesu](https://linux.die.net/man/1/kdesu)** (1), **[login](https://linux.die.net/man/1/login)** (1), **[login.defs](https://linux.die.net/man/5/login.defs)** (5), **[newgrp](https://linux.die.net/man/1/newgrp)** (1), **[nxtvepg](https://linux.die.net/man/1/nxtvepg)** (1), **[op](https://linux.die.net/man/1/op)** (1), **[pam](https://linux.die.net/man/3/pam)** (3), **[pam](https://linux.die.net/man/8/pam)** (8), **[pam_rootok](https://linux.die.net/man/8/pam_rootok)** (8), **[pam_xauth](https://linux.die.net/man/8/pam_xauth)** (8), **[passwd](https://linux.die.net/man/5/passwd)** (5), **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1), **[pts](https://linux.die.net/man/4/pts)** (4), **[sg](https://linux.die.net/man/1/sg)** (1), **[shadow](https://linux.die.net/man/5/shadow)** (5), **[sudo](https://linux.die.net/man/8/sudo)** (8), **[sudo_plugin](https://linux.die.net/man/8/sudo_plugin)** (8), **[sudoers](https://linux.die.net/man/5/sudoers)** (5), **[x11vnc](https://linux.die.net/man/1/x11vnc)** (1), **[xscreensaver](https://linux.die.net/man/1/xscreensaver)** (1)