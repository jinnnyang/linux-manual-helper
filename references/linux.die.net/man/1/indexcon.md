---
title: "indexcon(1): SELinux file context indexing tool - Linux man page"
source: "https://linux.die.net/man/1/indexcon"
---

# indexcon(1) - Linux man page

## Name

indexcon - SELinux file context indexing tool

## Synopsis

**indexcon** FILE [OPTIONS]

## Description

**indexcon** allows the user to index the file contexts on a SELinux system, beginning with the root directory ( / ) and recursing into subdirectories. The index will be written to FILE. The index can be searched using apol or findcon.

## Options

-d DIR, --directory=DIR
: Start scanning at directory DIR, and recurse through its subdirectories.

-h, --help
: Print help information and exit.

-V, --version
: Print version information and exit.

## Note

The indexcon utility always operates on "raw" SELinux file contexts. If the system has an installed translation library (i.e., libsetrans), those translations are ignored in favor of reading the original contexts from the filesystem.

## Author

This manual page was written by Jeremy A. Mowery <[jmowery@tresys.com](mailto:jmowery@tresys.com)>.

## Copyright

**Copyright** (C) 2003-2007 Tresys Technology, LLC

## Bugs

Please report bugs via an email to [setools-bugs@tresys.com](mailto:setools-bugs@tresys.com).

## See Also

***[apol](https://linux.die.net/man/1/apol)** (1)* , ***[findcon](https://linux.die.net/man/1/findcon)** (1)*

## Referenced By

**[replcon](https://linux.die.net/man/1/replcon)** (1)