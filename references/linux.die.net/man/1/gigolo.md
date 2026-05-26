---
title: gigolo(1) - Linux man page
source: "https://linux.die.net/man/1/gigolo"
---

# gigolo(1) - Linux man page

## Name

Gigolo -- a simple frontend to easily connect to remote filesystems with GIO/GVfs

## Synopsis

**gigolo** [ **option** ]

## Description

Gigolo is a frontend to easily manage connections to remote filesystems using GIO/GVfs. It allows you to quickly mount a remote filesystem and manage bookmarks to such.

Homepage: [http://www.uvena.de/gigolo/](http://www.uvena.de/gigolo/)

## Options

If called without any arguments, the Gigolo main window is shown.

**-i** , **--new-instance**
: Don't find and show an already running instance of Gigolo, instead force opening a new instance.

**-l** , **--list-schemes**
: Print a list of supported URI schemes and exit.

**-v** , **--verbose**
: Be verbose and print some more information to stdout.

**-V** , **--version**
: Show version information.

**-?** , **--help**
: Show help information and exit.

Gigolo supports all generic GTK options, a list is available on the help screen.

## Author

This manual page was written by Enrico Troeger. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2. A copy of this license can be found in the file COPYING included with the source code of this program.