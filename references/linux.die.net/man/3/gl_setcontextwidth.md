---
title: "gl_setcontextwidth(3): set dimension of context - Linux man page"
source: "https://linux.die.net/man/3/gl_setcontextwidth"
---

# gl_setcontextwidth(3) - Linux man page

## Name

gl_setcontextwidth, gl_setcontextheight - set the dimension of a context

## Synopsis

**#include <vgagl.h>**

**void gl_setcontextwidth(int** *w* **);**  
**void gl_setcontextheight(int** *h* **);**

## Description

Set the size of the current virtual context, effectively clipping everything to the top left corner of size ( *w* , *h* ).

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***svgalib.conf** (5)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***testgl** (1)* , ***plane** (1)* , ***wrapdemo** (1)* , ***[currentcontext](https://linux.die.net/man/3/currentcontext)** (3)* , ***[gl_allocatecontext](https://linux.die.net/man/3/gl_allocatecontext)** (3)* , ***[gl_disableclipping](https://linux.die.net/man/3/gl_disableclipping)** (3)* , ***[gl_enableclipping](https://linux.die.net/man/3/gl_enableclipping)** (3)* , ***[gl_freecontext](https://linux.die.net/man/3/gl_freecontext)** (3)* , ***[gl_getcontext](https://linux.die.net/man/3/gl_getcontext)** (3)* , ***[gl_setcontext](https://linux.die.net/man/3/gl_setcontext)** (3)* , ***[gl_setcontextvga](https://linux.die.net/man/3/gl_setcontextvga)** (3)* , ***[gl_setcontextvgavirtual](https://linux.die.net/man/3/gl_setcontextvgavirtual)** (3)* , ***[gl_setcontextvirtual](https://linux.die.net/man/3/gl_setcontextvirtual)** (3)* , ***[gl_setdisplaystart](https://linux.die.net/man/3/gl_setdisplaystart)** (3)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[gl_enablepageflipping](https://linux.die.net/man/3/gl_enablepageflipping)** (3)