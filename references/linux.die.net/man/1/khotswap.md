---
title: khotswap(1) - Linux man page
source: "https://linux.die.net/man/1/khotswap"
---

# khotswap(1) - Linux man page

## Name

khotswap - KDE utility for registering and unregistering hotswappable IDE hardware

## Synopsis

**khotswap** [--help] [--help-qt] [--help-kde] [--help-all] [--author] [-v | --version] [--license] [--] [--ide-controller **N** ] [--hotswap-path **PATH** ] [--systray]

## Description

khotswap is a KDE frontend for the ***[hotswap](https://linux.die.net/man/1/hotswap)** (1)* program. It allows you to interactively register and unregister hotswappable IDE devices, for example notebook computer modules, with the Linux kernel.

## Options

Additionally, the following flags are recognized:

**--help**
: Print a brief help text.

**--help-qt**
: Print help about Qt specific options.

**--help-kde**
: Print help about KDE specific options.

**--help**
: Print help about all recognized options.

**--author**
: Print information about the author of the program.

**-v** , **--version**
: Print version information.

**--license**
: Print information about the license of the program.

**--**
: Turns off option processing for all following command line arguments.

**--ide-controller** *N*
: Use IDE controller *N* .

**--hotswap-path** *PATH*
: Look for the hotswap executable at *PATH* .

**--systray**
: Only show the system tray icon at startup.

## Report Bugs

Report bugs to [t.stadelmann1@physics.ox.ac.uk](mailto:t.stadelmann1@physics.ox.ac.uk).

## Author

Written by Tim Stadelmann.

This manual page is based on an earlier version kindly contributed by Wouter Verhelst.

## See Also

***[hotswap](https://linux.die.net/man/1/hotswap)** (1)* , ***X** (7x)* .

## Copyright

Copyright © 2003 Tim Stadelmann.

Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License (GPL), Version 2 or any later version published by the Free Software Foundation.