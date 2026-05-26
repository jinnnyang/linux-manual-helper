---
title: partprobe(8) - Linux man page
source: "https://linux.die.net/man/8/partprobe"
---

# partprobe(8) - Linux man page

## Name

partprobe - inform the OS of partition table changes

## Synopsis

**partprobe** [ *-d* ] [ *-s* ] [ *devices...* ]

## Description

This manual page documents briefly the **partprobe** command.

**partprobe** is a program that informs the operating system kernel of partition table changes, by requesting that the operating system re-read the partition table.

## Options

This program uses short UNIX style options.

**-d**
: Don't update the kernel.

**-s**
: Show a summary of devices and their partitions.

**-h**
: Show summary of options.

**-v**
: Show version of program.

## See Also

***[parted](https://linux.die.net/man/8/parted)** (8)* .

## Author

This manual page was written by Timshel Knoll <[timshel@debian.org](mailto:timshel@debian.org)>, for the Debian GNU/Linux system (but may be used by others).

## Referenced By

**[addpart](https://linux.die.net/man/8/addpart)** (8), **[cfdisk](https://linux.die.net/man/8/cfdisk)** (8), **[delpart](https://linux.die.net/man/8/delpart)** (8), **[fdisk](https://linux.die.net/man/8/fdisk)** (8), **[partx](https://linux.die.net/man/8/partx)** (8), **[sfdisk](https://linux.die.net/man/8/sfdisk)** (8)