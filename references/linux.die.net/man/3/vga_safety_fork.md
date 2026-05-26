---
title: vga_safety_fork(3) - Linux man page
source: "https://linux.die.net/man/3/vga_safety_fork"
---

# vga_safety_fork(3) - Linux man page

## Name

vga_safety_fork - start a parallel process to restore the console at a crash

## Synopsis

**#include <vga.h>**

**void vga_safety_fork(void (*** *shutdown_routine* **)(void))**

## Description

Calling this at the start of a program results in a better chance of textmode being restored in case of a crash. However it has to raise the iopl level to 3 to work. This is a small security breach as it is inherited to any programs you fork of. However, some SVGA card drivers have to use ***iopl** (3)* anyway. If you use it call that function as the very first **vga_** function. Call it right before ***vga_init (3)*** **.** Note that **vga_safety_fork()** will already enter a graphicsmode. (For font and grafix state saving). Don't overestimate the power of this function. Your application will continue to run in background while a foreground application will restore a usable screen and graphics mode in case of a crash.

The ***[forktest](https://linux.die.net/man/6/forktest)** (6)* demo shows the principal operation. **(*** *shutdown_routine* **)()** is called when the system crashes. However, realize that the call will take in a forked copy of your program, you'll not have access to any globals modified after the **vga_safety_fork()** call!

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[forktest](https://linux.die.net/man/6/forktest)** (6)* , ***[vga_init](https://linux.die.net/man/3/vga_init)** (3)* ,

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[vga_runinbackground](https://linux.die.net/man/3/vga_runinbackground)** (3)