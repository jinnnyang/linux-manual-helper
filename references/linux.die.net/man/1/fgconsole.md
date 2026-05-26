---
title: "fgconsole(1): print number of active VT - Linux man page"
source: "https://linux.die.net/man/1/fgconsole"
---

# fgconsole(1) - Linux man page

## Name

fgconsole - print the number of the active VT.

## Synopsis

**fgconsole [** *--help* **|** *--version* **|** *--next-available* **]**

## Description

If the active Virtual Terminal is */dev/ttyN* , then prints *N* on standard output.

If the console is a serial console, then "serial" is printed instead.

*--next-available*
: Will show the next unallocated virtual terminal. Normally 6 virtual terminals are allocated, with number 7 used for X; this will return "8" in this case.

## Notes

Under *devfs* , the consoles are in */dev/vc/N* . *devfsd* may maintain symlinks for compatibility.

## See Also

***[chvt](https://linux.die.net/man/1/chvt)** (1)* .