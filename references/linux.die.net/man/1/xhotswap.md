---
title: xhotswap(1) - Linux man page
source: "https://linux.die.net/man/1/xhotswap"
---

# xhotswap(1) - Linux man page

## Name

xhotswap - Motif utility for registering and unregistering hotswappable IDE hardware

## Synopsis

**xhotswap** [ **-TOOLKITOPTION** ]... [--ide-controller **N** ] [--hotswap-path **PATH** ] [-h | --help] [-V | --version]

## Description

xhotswap is a Motif frontend for the ***[hotswap](https://linux.die.net/man/1/hotswap)** (1)* program. It allows you to interactively register and unregister hotswappable IDE devices, for example notebook computer modules, with the Linux kernel.

## Options

xhotswap accepts all of the standard X Toolkit command line options. Additionally, the following flags are recognized:

**--ide-controller** *N*
: Use IDE controller *N* .

**--hotswap-path** *PATH*
: Look for the hotswap executable at *PATH* .

**-h** , **--help**
: Print a brief help text and exit successfully.

**-V** , **--version**
: Print version information and exit successfully.

## Report Bugs

Report bugs to [t.stadelmann1@physics.ox.ac.uk](mailto:t.stadelmann1@physics.ox.ac.uk).

## Author

Written by Tim Stadelmann.

This manual page is based on an earlier version kindly contributed by Wouter Verhelst.

## See Also

***[hotswap](https://linux.die.net/man/1/hotswap)** (1)* , ***X** (7x)* .

## Copyright

Copyright © 2003 Wouter Verhelst, Tim Stadelmann.

Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License (GPL), Version 2 or any later version published by the Free Software Foundation.

## Referenced By

**[hotswaprc](https://linux.die.net/man/5/hotswaprc)** (5)