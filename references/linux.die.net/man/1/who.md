---
title: "who(1): who is logged on - Linux man page"
source: "https://linux.die.net/man/1/who"
---

# who(1) - Linux man page

## Name

who - show who is logged on

## Synopsis

**who** [ *OPTION* ]... [ *FILE | ARG1 ARG2* ]

## Description

Print information about users who are currently logged in.

**-a** , **--all**
: same as **-b -d --login -p -r -t -T -u**

**-b** , **--boot**
: time of last system boot

**-d** , **--dead**
: print dead processes

**-H** , **--heading**
: print line of column headings

**-l** , **--login**
: print system login processes

**--lookup**
: attempt to canonicalize hostnames via DNS

**-m**
: only hostname and user associated with stdin

**-p** , **--process**
: print active processes spawned by init

**-q** , **--count**
: all login names and number of users logged on

**-r** , **--runlevel**
: print current runlevel

**-s** , **--short**
: print only name, line, and time (default)

**-t** , **--time**
: print last system clock change

**-T** , **-w** , **--mesg**
: add user's message status as +, - or ?

**-u** , **--users**
: list users logged in

**--message**
: same as **-T**

**--writable**
: same as **-T**

**--help**
: display this help and exit

**--version**
: output version information and exit

If FILE is not specified, use /var/run/utmp. /var/log/wtmp as FILE is common. If ARG1 ARG2 given, **-m** presumed: 'am i' or 'mom likes' are usual.

## Author

Written by Joseph Arceneaux, David MacKenzie, and Michael Stone.

## Reporting Bugs

Report who bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report who translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

The full documentation for **who** is maintained as a Texinfo manual. If the **info** and **who** programs are properly installed at your site, the command

**info coreutils aqwho invocationaq**

should give you access to the complete manual.

## Referenced By

**[aterm](https://linux.die.net/man/1/aterm)** (1), **[finger](https://linux.die.net/man/1/finger)** (1), **[mksh](https://linux.die.net/man/1/mksh)** (1), **[rpc.rusersd](https://linux.die.net/man/8/rpc.rusersd)** (8), **[runlevel](https://linux.die.net/man/7/runlevel)** (7), **[runlevel](https://linux.die.net/man/8/runlevel)** (8), **[rusers](https://linux.die.net/man/1/rusers)** (1), **[rwho](https://linux.die.net/man/1/rwho)** (1), **[rxvt](https://linux.die.net/man/1/rxvt)** (1), **[talk](https://linux.die.net/man/1/talk)** (1), **[urxvt](https://linux.die.net/man/1/urxvt)** (1), **[urxvt-ml](https://linux.die.net/man/1/urxvt-ml)** (1), **[urxvt256c](https://linux.die.net/man/1/urxvt256c)** (1), **[urxvt256c-ml](https://linux.die.net/man/1/urxvt256c-ml)** (1), **[utmp](https://linux.die.net/man/5/utmp)** (5), **[w](https://linux.die.net/man/1/w)** (1), **[write](https://linux.die.net/man/1/write)** (1), **[x11vnc](https://linux.die.net/man/1/x11vnc)** (1)