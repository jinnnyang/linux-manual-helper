---
title: "jpilot(1): palm pilot desktop for /Unix - Linux man page"
source: "https://linux.die.net/man/1/jpilot"
---

# jpilot(1) - Linux man page

## Name

jpilot - A palm pilot desktop for Linux/Unix

## Synopsis

**jpilot [-a] [-A] [-d] [-h] [-v] [-s]**

## Description

J-Pilot is a desktop organizer application for the palm pilot and other Palm OS devices. It is similar in functionality to the one that 3Com/Palm distributes.

## Options

**-v**
: displays version and exits.

**-h**
: displays help and exits.

**-d**
: displays debug info to stdout.

**-a**
: ignore missed alarms since the last time this program was run.

**-A**
: ignore all alarms, past and future.

**-i**
: makes jpilot iconify itself upon launch.

**-s**
: 
  initiates a sync on the running jpilot instance.
  
  If you have more than one jpilot running at the same time the sync may not work as expected since nothing is done to support a multi-instance configuration.

## Environment

The PILOTPORT, and PILOTRATE env variables are used to specify which port to sync on, and at what speed.

If PILOTPORT is not set then it defaults to /dev/pilot.

## Bugs

See /usr/share/doc/jpilot/BUGS

## See Also

***[jpilot-sync](https://linux.die.net/man/1/jpilot-sync)** (1)*

## Author

Judd Montgomery <[judd@jpilot.org](mailto:judd@jpilot.org)>

## Referenced By

**[jpilot-dial](https://linux.die.net/man/1/jpilot-dial)** (1), **[jpilot-dump](https://linux.die.net/man/1/jpilot-dump)** (1)