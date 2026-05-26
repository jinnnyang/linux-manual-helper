---
title: "disable(8): stop/start printers/classes - Linux man page"
source: "https://linux.die.net/man/8/disable"
---

# disable(8) - Linux man page

## Name

(cups)disable/(cups)enable - stop/start printers and classes

## Synopsis

**disable** [ -E ] [ -c ] [ -h *server* ] [ -r *reason* ] **destination** (s)  
**cupsdisable** [ -E ] [ -c ] [ -h *server* ] [ -r *reason* ] **destination** (s)  
**enable** [ -E ] **destination** (s)  
**cupsenable** [ -E ] **destination** (s)

## Description

*enable* or *cupsenable* starts the named printers or classes.

*disable* or *cupsdisable* stops the named printers or classes. The following options may be used:

-c
: Cancels all jobs on the named destination.

-r [ *reason* ]
: Sets the message associated with the stopped state. If no reason is specified then the message is set to "Reason Unknown".

The *-E* option forces encryption when connecting to the server.

## Compatibility

The CUPS versions of *disable* and *enable* may ask the user for an access password depending on the printing system configuration. This differs from the System V versions which require the root user to execute these commands.

## See Also

***[accept](https://linux.die.net/man/8/accept)** (8)* or ***[cupsaccept](https://linux.die.net/man/8/cupsaccept)** (8)* , ***cancel** (1)* , ***[lp](https://linux.die.net/man/1/lp)** (1)* , ***[lpadmin](https://linux.die.net/man/8/lpadmin)** (8)* , ***lpstat** (1)* , ***[reject](https://linux.die.net/man/8/reject)** (8)* or ***[cupsreject](https://linux.die.net/man/8/cupsreject)** (8)* , CUPS Software Administrators Manual, http://localhost:631/documentation.html

## Copyright

Copyright 1993-2004 by Easy Software Products, All Rights Reserved.