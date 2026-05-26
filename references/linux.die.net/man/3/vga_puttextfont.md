---
title: vga_puttextfont(3) - Linux man page
source: "https://linux.die.net/man/3/vga_puttextfont"
---

# vga_puttextfont(3) - Linux man page

## Name

vga_gettextfont, vga_puttextfont - get/set the font used in text mode

## Synopsis

**#include <vga.h>**

**void vga_gettextfont(void *font);**  
**void vga_puttextfont(void *font);**

## Description

The functions gives access to the buffer where svgalib saves the font used by the kernel. This is used by the ***[restorefont](https://linux.die.net/man/1/restorefont)** (1)* , ***[savetextmode](https://linux.die.net/man/1/savetextmode)** (1)* , and ***[textmode](https://linux.die.net/man/1/textmode)** (1)* utilities to restore a possibly screwed console font.

The font buffer occupies 8192 bytes. However, versions 1.2.13 and later use a larger buffer internally and the size of the buffers passed to ***vga_gettextfont** (3)* and ***vga_puttextfont** (3)* can be set with ***[vga_ext_set](https://linux.die.net/man/3/vga_ext_set)** (3)* .

The functions give access to the internal buffers of svgalib, **not** the font tables of the VGA card. This means that both functions must be called in graphics mode and a newly set font takes effect only at the next **vga_setmode(TEXT)** call.

## See Also

***[vga_setmode](https://linux.die.net/man/3/vga_setmode)** (3)* , ***[vga_ext_set](https://linux.die.net/man/3/vga_ext_set)** (3)* , ***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[restorefont](https://linux.die.net/man/1/restorefont)** (1)* , ***[restoretextmode](https://linux.die.net/man/1/restoretextmode)** (1)* , ***[restorepalette](https://linux.die.net/man/1/restorepalette)** (1)* , ***[savetextmode](https://linux.die.net/man/1/savetextmode)** (1)* , ***[textmode](https://linux.die.net/man/1/textmode)** (1)* , ***[vga_dumpregs](https://linux.die.net/man/3/vga_dumpregs)** (3)* , ***[vga_gettextmoderegs](https://linux.die.net/man/3/vga_gettextmoderegs)** (3)* , ***[dumpreg](https://linux.die.net/man/1/dumpreg)** (1)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.