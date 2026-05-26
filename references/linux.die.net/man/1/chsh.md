---
title: "chsh(1): change your login shell - Linux man page"
source: "https://linux.die.net/man/1/chsh"
---

# chsh(1) - Linux man page

## Name

chsh - change your login shell

## Synopsis

**chsh** [ **-s** *shell* ] [ **-l** ] [ **-u** ] [ **-v** ] [ *username* ]

## Description

**chsh** is used to change your login shell. If a shell is not given on the command line, **chsh** prompts for one.

### Valid Shells

**chsh** will accept the full pathname of any executable file on the system. However, it will issue a warning if the shell is not listed in the */etc/shells* file. On the other hand, it can also be configured such that it will only accept shells listed in this file, unless you are root.

## Options

**-s, --shell** *shell*
: Specify your login shell.

**-l, --list-shells**
: Print the list of shells listed in */etc/shells* and exit.

**-u, --help**
: Print a usage message and exit.

**-v, --version**
: Print version information and exit.

## See Also

***[login](https://linux.die.net/man/1/login)** (1)* , ***[passwd](https://linux.die.net/man/5/passwd)** (5)* , ***[shells](https://linux.die.net/man/5/shells)** (5)*

## Author

Salvatore Valente <[svalente@mit.edu](mailto:svalente@mit.edu)>

## Availability

The chsh command is part of the util-linux-ng package and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

## Referenced By

**[ash](https://linux.die.net/man/1/ash)** (1), **[dash](https://linux.die.net/man/1/dash)** (1), **[groupadd](https://linux.die.net/man/8/groupadd)** (8), **[groupdel](https://linux.die.net/man/8/groupdel)** (8), **[groupmems](https://linux.die.net/man/8/groupmems)** (8), **[groupmod](https://linux.die.net/man/8/groupmod)** (8), **[intro](https://linux.die.net/man/1/intro)** (1), **[useradd](https://linux.die.net/man/8/useradd)** (8), **[userdel](https://linux.die.net/man/8/userdel)** (8), **[userhelper](https://linux.die.net/man/8/userhelper)** (8), **[usermod](https://linux.die.net/man/8/usermod)** (8), **[ypchfn](https://linux.die.net/man/1/ypchfn)** (1)