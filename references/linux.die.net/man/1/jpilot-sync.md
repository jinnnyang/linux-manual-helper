---
title: jpilot-sync(1) - Linux man page
source: "https://linux.die.net/man/1/jpilot-sync"
---

# jpilot-sync(1) - Linux man page

## Name

jpilot-sync - A command line tool for syncing jpilot databases to a Palm OS device.

## Synopsis

**jpilot-sync [-b] [-d] [-h] [-l] [-P] [-p port] [-v]**

## Description

J-Pilot preferences are read to get port, rate, number of backups, etc. They are read from the directory *$JPILOT_HOME/.jpilot/jpilot.rc*

## Options

**-v**
: Print out the version and exit.

**-h**
: Print out help and exit.

**-d**
: run in debug mode.

**-P**
: do not load plugins.

**-b**
: Do a sync and then a backup, otherwise just do a sync.

**-l**
: Stay in a loop, otherwise sync once and exit.

**-p** *port*
: Use this port to sync with instead of using preferences or the default of /dev/jpilot.

## Bugs

See /usr/share/doc/jpilot/BUGS

## See Also

***[jpilot](https://linux.die.net/man/1/jpilot)** (1)*

## Author

Judd Montgomery <[judd@jpilot.org](mailto:judd@jpilot.org)>