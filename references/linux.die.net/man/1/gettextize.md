---
title: gettextize(1) - Linux man page
source: "https://linux.die.net/man/1/gettextize"
---

# gettextize(1) - Linux man page

## Name

gettextize - install or upgrade gettext infrastructure

## Synopsis

**gettextize** [ *OPTION* ]... [ *package-dir* ]

## Description

Prepares a source package to use gettext.

## Options

**--help**
: print this help and exit

**--version**
: print version information and exit

**-f** , **--force**
: force writing of new files even if old exist

**--intl**
: install libintl in a subdirectory

**--po-dir** = *DIR*
: specify directory with PO files

**--no-changelog**
: don't update or create ChangeLog files

**--symlink**
: make symbolic links instead of copying files

**-n** , **--dry-run**
: print modifications but don't perform them

## Author

Written by Ulrich Drepper

## Reporting Bugs

Report bugs to <[bug-gnu-gettext@gnu.org](mailto:bug-gnu-gettext@gnu.org)>.

## Copyright

Copyright © 1995-1998, 2000-2007 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

The full documentation for **gettextize** is maintained as a Texinfo manual. If the **info** and **gettextize** programs are properly installed at your site, the command

**info gettextize**

should give you access to the complete manual.

## Referenced By

**[glib-gettextize](https://linux.die.net/man/1/glib-gettextize)** (1)