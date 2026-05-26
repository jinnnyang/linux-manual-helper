---
title: cupsaccept(8) - Linux man page
source: "https://linux.die.net/man/8/cupsaccept"
---

# cupsaccept(8) - Linux man page

## Name

cupsaccept/cupsreject - accept/reject jobs sent to a destination

## Synopsis

**cupsaccept** [ -E ] [ -U *username* ] [ -h *hostname[:port]* ] **destination** (s)  
**cupsreject** [ -E ] [ -U *username* ] [ -h *hostname[:port]* ] [ -r *reason* ] **destination** (s)

## Description

*cupsaccept* instructs the printing system to accept print jobs to the specified destinations.

*cupsreject* instructs the printing system to reject print jobs to the specified destinations. The *-r* option sets the reason for rejecting print jobs. If not specified the reason defaults to "Reason Unknown".

## Options

The following options are supported by both *cupsaccept* and *cupsreject* :

-E
: Forces encryption when connecting to the server.

-U username
: Sets the username that is sent when connecting to the server.

-h hostname[:port]
: Chooses an alternate server.

-r "reason"
: Sets the reason string that is shown for a printer that is rejecting jobs.

## Compatibility

Unlike the System V printing system, CUPS allows printer names to contain any printable character except SPACE, TAB, "/", or "#". Also, printer and class names are *not* case-sensitive.

The CUPS versions of *accept* and *reject* may ask the user for an access password depending on the printing system configuration. This differs from the System V versions which require the root user to execute these commands.

## See Also

***cancel** (1)* , ***[cupsenable](https://linux.die.net/man/8/cupsenable)** (8)* , ***[lp](https://linux.die.net/man/1/lp)** (1)* , ***[lpadmin](https://linux.die.net/man/8/lpadmin)** (8)* , ***lpstat** (1)* ,  
http://localhost:631/help

## Copyright

Copyright 2007-2009 by Apple Inc.

## Referenced By

**[enable](https://linux.die.net/man/8/enable)** (8), **[lpc-cups](https://linux.die.net/man/8/lpc-cups)** (8)