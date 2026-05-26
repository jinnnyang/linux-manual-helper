---
title: vga_getmodenumber(3) - Linux man page
source: "https://linux.die.net/man/3/vga_getmodenumber"
---

# vga_getmodenumber(3) - Linux man page

## Name

vga_getmodenumber - return a number for the given video mode

## Synopsis

**#include <vga.h>**

**int vga_getmodenumber(char *** *name* **);**

## Description

The function parses **name* and tries to find a videomode corresponding on it. **name* is parsed case insensitive and should be either an integer string just giving a mode number or consist of a capital **G** followed by the **amount of x pixels** , followed by a lower case **x** , followed by the **amount of y pixels** , followed by a lower case **x** . Finally the number of different colors is appended. Here the shortcuts **32K** , **64K** , **16M** , and **16M4** are used for 32768, 65536, and 16777216 are used. The last refers also to 16777216 which are store in 4 bytes (highest address byte unused) for easier screen access.

For unsupported values or the string "PROMPT" the value -1 is returned. Also a irritating error message is printed to stdout. This is used during parsing the **SVGALIB_DEFAULT_MODE** environment variable. Probably it should not be used for anything else.

## Example

**vga_getmodenumber("G640x480x256")** returns **10.**

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[vgatest](https://linux.die.net/man/6/vgatest)** (6)* , ***[vga_hasmode](https://linux.die.net/man/3/vga_hasmode)** (3)* , ***vga_modeinfo** (3)* , ***[vga_setmode](https://linux.die.net/man/3/vga_setmode)** (3)* , ***[vga_lastmodenumber](https://linux.die.net/man/3/vga_lastmodenumber)** (3)* , ***[vga_getcurrentmode](https://linux.die.net/man/3/vga_getcurrentmode)** (3)* , ***[vga_getdefaultmode](https://linux.die.net/man/3/vga_getdefaultmode)** (3)* , ***[vga_getmodename](https://linux.die.net/man/3/vga_getmodename)** (3)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[vga_getmodeinfo](https://linux.die.net/man/3/vga_getmodeinfo)** (3)