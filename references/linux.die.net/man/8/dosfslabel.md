---
title: "dosfslabel(8): set/get MS-DOS filesystem label - Linux man page"
source: "https://linux.die.net/man/8/dosfslabel"
---

# dosfslabel(8) - Linux man page

## Name

dosfslabel - set or get a MS-DOS filesystem label

## Synopsis

**dosfslabel** *device* [ *label* ]

## Description

This manual page documents briefly the **dosfslabel** command.

**dosfslabel** set or gets a MS-DOS filesystem label from a given *device* . If *label* is omitted, then the label name of the specified *device* is written on the standard output.

*label* can't be longer than 11 characters.

## Options

**-h** , **--help**

: Displays a help message.

**-V** , **--version**
: Shows version.

## See Also

**[mkfs.msdos](https://linux.die.net/man/8/mkfs.msdos)** (8), **[mkdosfs](https://linux.die.net/man/8/mkdosfs)** (8)

## Authors

**dosfslabel** is Copyright 2007 Red Hat, Inc.

Some portions are Copyright 1998 Roman Hodek.

Some portions are Copyright 1993 Werner Almesberger.

This manual page was written by François Wendling <[frwendling@free.fr](mailto:frwendling@free.fr)> for the Debian GNU/Linux system (but may be used by others).