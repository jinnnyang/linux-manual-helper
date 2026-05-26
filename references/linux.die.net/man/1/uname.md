---
title: "uname(1): print system info - Linux man page"
source: "https://linux.die.net/man/1/uname"
---

# uname(1) - Linux man page

## Name

uname - print system information

## Synopsis

**uname** [ *OPTION* ]...

## Description

Print certain system information. With no OPTION, same as **-s** .

**-a** , **--all**
: print all information, in the following order, except omit **-p** and **-i** if unknown:

**-s** , **--kernel-name**
: print the kernel name

**-n** , **--nodename**
: print the network node hostname

**-r** , **--kernel-release**
: print the kernel release

**-v** , **--kernel-version**
: print the kernel version

**-m** , **--machine**
: print the machine hardware name

**-p** , **--processor**
: print the processor type or "unknown"

**-i** , **--hardware-platform**
: print the hardware platform or "unknown"

**-o** , **--operating-system**
: print the operating system

**--help**
: display this help and exit

**--version**
: output version information and exit

## Author

Written by David MacKenzie.

## Reporting Bugs

Report uname bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report uname translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

***[arch](https://linux.die.net/man/1/arch)** (1)* , ***[uname](https://linux.die.net/man/2/uname)** (2)*

The full documentation for **uname** is maintained as a Texinfo manual. If the **info** and **uname** programs are properly installed at your site, the command

**info coreutils aquname invocationaq**

should give you access to the complete manual.

## Referenced By

**[flea](https://linux.die.net/man/1/flea)** (1), **[lsof](https://linux.die.net/man/8/lsof)** (8)