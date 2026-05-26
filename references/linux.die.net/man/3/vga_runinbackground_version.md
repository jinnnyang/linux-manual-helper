---
title: vga_runinbackground_version(3) - Linux man page
source: "https://linux.die.net/man/3/vga_runinbackground_version"
---

# vga_runinbackground_version(3) - Linux man page

## Name

vga_runinbackground_version - returns the version of the current background support

## Synopsis

**#include <vga.h>**

**int vga_runinbackground_version(void);**

## Description

returns the version of the current background support which is 1 (uses proc-fs). In case svgalib is compiled without background support, 0 is returned. See ***[vga_runinbackground](https://linux.die.net/man/3/vga_runinbackground)** (3)* for more information on background support.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[bg_test](https://linux.die.net/man/6/bg_test)** (6)* , ***[vga_runinbackground](https://linux.die.net/man/3/vga_runinbackground)** (3)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The function was implemented and documented by Pekka T. Alaruikka <[alaruik@cc.hut.fi](mailto:alaruik@cc.hut.fi)> & Michael Friman <no email>.

## Referenced By

**[vga_accel](https://linux.die.net/man/3/vga_accel)** (3), **[vga_init](https://linux.die.net/man/3/vga_init)** (3), **[vga_lockvc](https://linux.die.net/man/3/vga_lockvc)** (3), **[vga_oktowrite](https://linux.die.net/man/3/vga_oktowrite)** (3), **[vga_unlockvc](https://linux.die.net/man/3/vga_unlockvc)** (3)