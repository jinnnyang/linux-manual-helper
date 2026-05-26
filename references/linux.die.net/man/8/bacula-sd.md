---
title: "bacula-sd(8): Bacula's Storage Daemon - Linux man page"
source: "https://linux.die.net/man/8/bacula-sd"
---

# bacula-sd(8) - Linux man page

## Name

**bacula-sd** - Bacula's Storage Daemon

## Synopsis

**bacula-sd** [ *options* ]

## Description

This manual page documents briefly the **bacula-sd** command.  
Bacula's Storage Daemon acts as the interface between the Bacula network backup system and a tape drive/autochanger or filesystem where the backups will be stored.

## Options

**-c** *file*

: Specify the configuration file to use.

**-d** *nn*

Set debug level to *nn* .

**-dt**

Print timestamp in debug output.

**-f**

Run in foreground (for debugging).
**-g** *group*
: Set the group/gid to run as.

**-p**

Proceed inspite of I/O errors

**-s**

No signals (for debugging).

**-t**

Test the configuration file and report errors.
**-u** *user*
: Set the username/uid to run as.

**-v**

Set verbose mode.

**-?**

Show version and usage of program.

## See Also

**[bacula-dir](https://linux.die.net/man/8/bacula-dir)** (8), **[bacula-fd](https://linux.die.net/man/8/bacula-fd)** (8).

## Author

This manual page was written by Jose Luis Tallon <[jltallon@adv-solutions.net](mailto:jltallon@adv-solutions.net)>.