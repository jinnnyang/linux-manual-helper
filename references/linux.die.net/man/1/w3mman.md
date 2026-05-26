---
title: w3mman(1) - Linux man page
source: "https://linux.die.net/man/1/w3mman"
---

# w3mman(1) - Linux man page

## Name

w3mman - an interface to the on-line reference manuals by ***[w3m](https://linux.die.net/man/1/w3m)** (1)*

## Synopsis

**w3mman** [-M *path* ] [ *section* ] *page*  
**w3mman** [-M *path* ] -k *keyword*  
**w3mman** -l *file*

## Description

**w3mman** is the system's manual pager by ***[w3m](https://linux.die.net/man/1/w3m)** (1)* .

## Options

A summary of options is included below.

**-M** *path*
: Specify *path* as MANPATH.

**-k** *keyword*
: Specify *keyword.*

**-l** *file*
: Specify a *file.*

## Environment

**W3MMAN_W3M**
: If W3MMAN_W3M is set, its value is used instead of w3m.

**W3MMAN_MAN**
: If W3MMAN_MAN is set, its value is used instead of /usr/bin/man.

## Files

*/usr/libexec/w3m/cgi-bin/w3mman2html.cgi*
: convert manual page to html.

## See Also

***[man](https://linux.die.net/man/1/man)** (1)* , ***[w3m](https://linux.die.net/man/1/w3m)** (1)* .

## Author

This manual page was written by Fumitoshi UKAI <[ukai@debian.or.jp](mailto:ukai@debian.or.jp)>, for the Debian GNU/Linux system (but may be used by others).