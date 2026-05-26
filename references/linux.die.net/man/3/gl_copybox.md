---
title: "gl_copybox(3): copy rectangular screen area - Linux man page"
source: "https://linux.die.net/man/3/gl_copybox"
---

# gl_copybox(3) - Linux man page

## Name

gl_copybox - copy a rectangular screen area

## Synopsis

**#include <vgagl.h>**

**void gl_copybox(int** *x1* **, int** *y1* **, int** *w* **, int** *h* **, int** *x2* **, int** *y2* **);**

## Description

Copy the rectangular area at **(x1** , **y1** ) of size **(w** , **h** ), to **(x2** , **y2** ) (screencopy).

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***svgalib.conf** (5)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***testgl** (1)* , ***plane** (1)* , ***wrapdemo** (1)* , ***[gl_copyboxfromcontext](https://linux.die.net/man/3/gl_copyboxfromcontext)** (3)* , ***[gl_copyboxtocontext](https://linux.die.net/man/3/gl_copyboxtocontext)** (3)* , ***[gl_copyscreen](https://linux.die.net/man/3/gl_copyscreen)** (3)* , ***[gl_fillbox](https://linux.die.net/man/3/gl_fillbox)** (3)* , ***[gl_getbox](https://linux.die.net/man/3/gl_getbox)** (3)* , ***[gl_putbox](https://linux.die.net/man/3/gl_putbox)** (3)* , ***[gl_putboxmask](https://linux.die.net/man/3/gl_putboxmask)** (3)* , ***[gl_putboxmaskcompiled](https://linux.die.net/man/3/gl_putboxmaskcompiled)** (3)* , ***[gl_putboxpart](https://linux.die.net/man/3/gl_putboxpart)** (3)* , ***[gl_scalebox](https://linux.die.net/man/3/gl_scalebox)** (3)* ,

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[gl_enableclipping](https://linux.die.net/man/3/gl_enableclipping)** (3), **[gl_enablepageflipping](https://linux.die.net/man/3/gl_enablepageflipping)** (3)