---
title: "imlib-config(1): Imlib/GDK-Imlib Library config - Linux man page"
source: "https://linux.die.net/man/1/imlib-config"
---

# imlib-config(1) - Linux man page

## Name

imlib-config - Display Imlib and GDK-Imlib Library Configuration

## Synopsis

**imlib-config** *OPTION* **[** *OPTION* **... ]**

## Description

**imlib-config** is a script that is used to display what compiler flags and libraries were used when Imlib and GDK-Imlib were built.

Note that **imlib-config** is not the same as the **imlib_config** program.

## Options

--version
: Imlib/GDK-Imlib version information

--prefix
: displays prefix of directory where Imlib and GDK-Imlib were installed.

--exec-prefix
: displays exec-prefix of directory where Imlib and GDK-Imlib were installed.

--cflags
: C pre-processor and compiler flags for use with Imlib.

--cflags-gdk
: C pre-processor and compiler flags for use with GDK-Imlib

--libs
: Imlib library linking information

--libs-gdk
: GDK-Imlib library linking information

## See Also

***[imlib_config](https://linux.die.net/man/1/imlib_config)** (1)*

## Author

Ossama Othman <[ossama@debian.org](mailto:ossama@debian.org)>