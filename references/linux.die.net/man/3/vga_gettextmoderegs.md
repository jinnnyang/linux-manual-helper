---
title: vga_gettextmoderegs(3) - Linux man page
source: "https://linux.die.net/man/3/vga_gettextmoderegs"
---

# vga_gettextmoderegs(3) - Linux man page

## Name

vga_gettextmoderegs, vga_settextmoderegs - get/set the vga state used in text mode

## Synopsis

**#include <vga.h>**

**void vga_gettextmoderegs(void *state);**  
**void vga_settextmoderegs(void *state);**

## Description

The functions gives access to the buffer where svgalib saves the vga state which is use when the kernel displays text on the SVGA. This is used by the ***[restoretextmode](https://linux.die.net/man/1/restoretextmode)** (1)* , ***[savetextmode](https://linux.die.net/man/1/savetextmode)** (1)* , and ***[textmode](https://linux.die.net/man/1/textmode)** (1)* utilities to restore a possibly screwed console.

The buffer currently occupies 385 bytes. It can't do any harm to make it substantially larger to allow for future enhancements.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[restorefont](https://linux.die.net/man/1/restorefont)** (1)* , ***[restoretextmode](https://linux.die.net/man/1/restoretextmode)** (1)* , ***[restorepalette](https://linux.die.net/man/1/restorepalette)** (1)* , ***[savetextmode](https://linux.die.net/man/1/savetextmode)** (1)* , ***[textmode](https://linux.die.net/man/1/textmode)** (1)* , ***[vga_dumpregs](https://linux.die.net/man/3/vga_dumpregs)** (3)* , ***[vga_gettextfont](https://linux.die.net/man/3/vga_gettextfont)** (3)* , ***[dumpreg](https://linux.die.net/man/1/dumpreg)** (1)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[vga_puttextfont](https://linux.die.net/man/3/vga_puttextfont)** (3)