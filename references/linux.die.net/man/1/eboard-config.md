---
title: eboard-config(1) - Linux man page
source: "https://linux.die.net/man/1/eboard-config"
---

# eboard-config(1) - Linux man page

## Name

eboard-config - program to get information about the installed eboard.

## Synopsis

eboard-config [ *--prefix|--datadir|--bindir|--version* ]

## Description

This manual page briefly documents the **eboard-config** command. This manual page was contributed by the developers of the Debian GNU/Linux distribution.

eboard-config reports the installation options that the currently installed version of eboard was compiled with.

## Options

**--prefix**
: Returns the prefix under which eboard was installed.

**--datadir**
: Returns the location in which eboard datafiles were installed.

**--bindir**
: Returns the directory in which the eboard binaries were install

**--version**
: Outputs the current eboard version to stdout.

## Author

This manual page was written by Daniel Burrows <[dburrows@debian.org](mailto:dburrows@debian.org)>, for the Debian GNU/Linux system, but may be used by others.

## Referenced By

**[eboard-addtheme](https://linux.die.net/man/1/eboard-addtheme)** (1)