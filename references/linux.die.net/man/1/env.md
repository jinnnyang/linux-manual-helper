---
title: "env(1): run program in modified environment - Linux man page"
source: "https://linux.die.net/man/1/env"
---

# env(1) - Linux man page

## Name

env - run a program in a modified environment

## Synopsis

**env** [ *OPTION* ]... [ *-* ] [ *NAME=VALUE* ]... [ *COMMAND* [ *ARG* ]...]

## Description

Set each NAME to VALUE in the environment and run COMMAND.

**-i** , **--ignore-environment**
: start with an empty environment

**-0** , **--null**
: end each output line with 0 byte rather than newline

**-u** , **--unset** = *NAME*
: remove variable from the environment

**--help**
: display this help and exit

**--version**
: output version information and exit

A mere - implies **-i** . If no COMMAND, print the resulting environment.

## Author

Written by Richard Mlynarik and David MacKenzie.

## Reporting Bugs

Report env bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report env translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

The full documentation for **env** is maintained as a Texinfo manual. If the **info** and **env** programs are properly installed at your site, the command

**info coreutils aqenv invocationaq**

should give you access to the complete manual.

## Referenced By

**[ksh93](https://linux.die.net/man/1/ksh93)** (1), **[tgif](https://linux.die.net/man/1/tgif)** (1)