---
title: "mknod(1): make block/char special files - Linux man page"
source: "https://linux.die.net/man/1/mknod"
---

# mknod(1) - Linux man page

## Name

mknod - make block or character special files

## Synopsis

**mknod** [ *OPTION* ]... *NAME TYPE* [ *MAJOR MINOR* ]

## Description

Create the special file NAME of the given TYPE.

Mandatory arguments to long options are mandatory for short options too.

**-m** , **--mode** = *MODE*
: set file permission bits to MODE, not a=rw - umask

**-Z** , **--context** = *CTX*
: set the SELinux security context of NAME to CTX

**--help**
: display this help and exit

**--version**
: output version information and exit

Both MAJOR and MINOR must be specified when TYPE is b, c, or u, and they must be omitted when TYPE is p. If MAJOR or MINOR begins with 0x or 0X, it is interpreted as hexadecimal; otherwise, if it begins with 0, as octal; otherwise, as decimal. TYPE may be:

b
: create a block (buffered) special file

c, u
: create a character (unbuffered) special file

p
: create a FIFO

NOTE: your shell may have its own version of mknod, which usually supersedes the version described here. Please refer to your shell's documentation for details about the options it supports.

## Author

Written by David MacKenzie.

## Reporting Bugs

Report mknod bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report mknod translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

***[mknod](https://linux.die.net/man/2/mknod)** (2)*

The full documentation for **mknod** is maintained as a Texinfo manual. If the **info** and **mknod** programs are properly installed at your site, the command

**info coreutils aqmknod invocationaq**

should give you access to the complete manual.

## Referenced By

**[console](https://linux.die.net/man/4/console)** (4), **[console_ioctl](https://linux.die.net/man/4/console_ioctl)** (4), **[cycbuff.conf](https://linux.die.net/man/5/cycbuff.conf)** (5), **[fd](https://linux.die.net/man/4/fd)** (4), **[full](https://linux.die.net/man/4/full)** (4), **[hd](https://linux.die.net/man/4/hd)** (4), **[hier](https://linux.die.net/man/7/hier)** (7), **[initrd](https://linux.die.net/man/4/initrd)** (4), **[jk_init](https://linux.die.net/man/8/jk_init)** (8), **[lilo.conf](https://linux.die.net/man/5/lilo.conf)** (5), **[lp](https://linux.die.net/man/4/lp)** (4), **[mem](https://linux.die.net/man/4/mem)** (4), **[perlipc](https://linux.die.net/man/1/perlipc)** (1), **[ram](https://linux.die.net/man/4/ram)** (4), **[random](https://linux.die.net/man/4/random)** (4), **[tty](https://linux.die.net/man/4/tty)** (4), **[ttys](https://linux.die.net/man/4/ttys)** (4), **[zero](https://linux.die.net/man/4/zero)** (4)