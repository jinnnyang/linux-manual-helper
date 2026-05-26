---
title: drv(7) - Linux man page
source: "https://linux.die.net/man/7/drv"
---

# drv(7) - Linux man page

## Name

drv - cups driver interface for ppd compiler files

## Synopsis

**drv list**  
**drv cat** *drv:///filename.drv/pcfilename*

## Description

*drv* lists and compiles PPDC source files installed in the /usr/share/cups/drv and (on Mac OS X) /Library/Printers/PPDs/Contents/Resources directories on behalf of the scheduler, ***[cupsd](https://linux.die.net/man/8/cupsd)** (8)* .

The first form of the command lists all of the PPD files that can be produced by the driver information files in the two directories.

The second form of the command compiles the requested PPD and sends it to the standard output.

## See Also

***[ppdc](https://linux.die.net/man/1/ppdc)** (1)* , ***[ppdhtml](https://linux.die.net/man/1/ppdhtml)** (1)* , ***[ppdi](https://linux.die.net/man/1/ppdi)** (1)* , ***[ppdmerge](https://linux.die.net/man/1/ppdmerge)** (1)* , ***[ppdpo](https://linux.die.net/man/1/ppdpo)** (1)* , ***[ppdcfile](https://linux.die.net/man/5/ppdcfile)** (5)*  
http://localhost:631/help

## Copyright

Copyright 2008-2009 by Apple Inc.