---
title: vga_lockvc(3) - Linux man page
source: "https://linux.die.net/man/3/vga_lockvc"
---

# vga_lockvc(3) - Linux man page

## Name

vga_lockvc - disables virtual console switching for safety

## Synopsis

**#include <vga.h>**

**void vga_lockvc(void);**

## Description

Disables virtual console switching for safety. Recommended when doing register I/O or low-level device handling. Used by mouse functions. Also useful in conjunction with background running.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[bg_test](https://linux.die.net/man/6/bg_test)** (6)* , ***[vga_oktowrite](https://linux.die.net/man/3/vga_oktowrite)** (3)* , ***[vga_runinbackground](https://linux.die.net/man/3/vga_runinbackground)** (3)* , ***[vga_runinbackground_version](https://linux.die.net/man/3/vga_runinbackground_version)** (3)* , ***[vga_unlockvc](https://linux.die.net/man/3/vga_unlockvc)** (3)* ,

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[joystick_init](https://linux.die.net/man/3/joystick_init)** (3), **[vga_accel](https://linux.die.net/man/3/vga_accel)** (3), **[vga_bitblt](https://linux.die.net/man/3/vga_bitblt)** (3), **[vga_blitwait](https://linux.die.net/man/3/vga_blitwait)** (3), **[vga_fillblt](https://linux.die.net/man/3/vga_fillblt)** (3), **[vga_hlinelistblt](https://linux.die.net/man/3/vga_hlinelistblt)** (3), **[vga_imageblt](https://linux.die.net/man/3/vga_imageblt)** (3)