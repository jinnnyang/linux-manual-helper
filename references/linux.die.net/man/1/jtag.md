---
title: "jtag(1): UrJTAG command shell - Linux man page"
source: "https://linux.die.net/man/1/jtag"
---

# jtag(1) - Linux man page

## Name

jtag - UrJTAG command shell

## Synopsis

**jtag** [-hinqv] *file* **...**

## Description

UrJTAG is a software package which enables working with JTAG-aware (IEEE 1149.1) hardware devices (parts) and boards through JTAG adapter.

## Options

*-h,* --help
: Display a short help text and exit.

*-i,* --interactive
: Enter interactive mode after executing commands from files (this is the default if no files are named on the command line).

*-n,* --norc
: Disable reading ~/.jtag/rc on startup.

*-q,* --quiet
: Do not print help on startup.

*-v,* --version
: Display version information and exit.

## Arguments

If arguments remain after option processing, they are taken as names of files containing JTAG commands, one per line. Unless the *--interactive* option was specified, the program will exit after processing the commands from the file[s].

## Files

*~/.jtag/rc*

A per-user text file containing JTAG commands to execute at startup.

*/usr/share/urjtag*

Data files about various CPUs, flash chips etc.

## Bugs

Bugs are tracked at the project homepage, [http://www.urjtag.org](http://www.urjtag.org/).

## See Also

***[bsdl2jtag](https://linux.die.net/man/1/bsdl2jtag)** (1)*

## Authors

Authors and contributors are listed in the AUTHORS and THANKS files in the source documentation.

## History

JTAG Tools originally have been developed as part of the openwince project by Marcel Telka. They became an independent project named UrJTAG in late 2007.

## Referenced By

**[openocd](https://linux.die.net/man/1/openocd)** (1)