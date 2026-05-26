---
title: runx(1) - Linux man page
source: "https://linux.die.net/man/1/runx"
---

# runx(1) - Linux man page

## Name

runx - try to overcome problems of Xfree96 restoring textmode using svgalib.

## Synopsis

**runx**

## Description

If XFree86 corrupts your textmode font, try putting ***[restorefont](https://linux.die.net/man/1/restorefont)** (1)* in your path and use the shell script **runx** to run X. **runx** saves the VGA font data in */tmp/fontdata* , and restores it when you exit X.

The **runx** script actually is:

> **#!/bin/sh**  
> **echo Saving font in /tmp/fontdata**  
> **restorefont -w /tmp/fontdata**  
> **startx**  
> **echo Restoring font from /tmp/fontdata**  
> **restorefont -r /tmp/fontdata**

Note that this doesn't help with syncing problems.

A more rigorous alternative is to run the ***[savetextmode](https://linux.die.net/man/1/savetextmode)** (1)* script before running X, and ***[textmode](https://linux.die.net/man/1/textmode)** (1)* after. This will restore the textmode registers and the VGA palette in addition to the VGA font.

Assuming that ***[savetextmode](https://linux.die.net/man/1/savetextmode)** (1)* and ***[textmode](https://linux.die.net/man/1/textmode)** (1)* are in your **PATH** the **runx** script would then look like:

> **#!/bin/sh**  
> **echo Saving SVGA state**  
> **savetextmode**  
> **startx**  
> **echo restoring SVGA state**  
> **textmode**

This utility is part of svgalib and can be found in the *utils/* subdirectory of the original svgalib distribution. However, it is not installed by default, s.t. it is unclear where you can find it if your svgalib was install by a linux distribution.

However, this is no big deal as it was printed out above already ;-).

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[convfont](https://linux.die.net/man/1/convfont)** (1)* , ***[dumpreg](https://linux.die.net/man/1/dumpreg)** (1)* , ***[restorefont](https://linux.die.net/man/1/restorefont)** (1)* , ***[restorepalette](https://linux.die.net/man/1/restorepalette)** (1)* , ***[restoretextmode](https://linux.die.net/man/1/restoretextmode)** (1)* , ***[fix132x43](https://linux.die.net/man/1/fix132x43)** (1)* , ***[savetextmode](https://linux.die.net/man/1/savetextmode)** (1)* , ***[setmclk](https://linux.die.net/man/1/setmclk)** (1)* , ***[textmode](https://linux.die.net/man/1/textmode)** (1)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced utility as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.