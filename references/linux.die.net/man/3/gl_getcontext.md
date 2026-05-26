---
title: "gl_getcontext(3): current graphics contents - Linux man pagetemu"
source: "https://linux.die.net/man/3/gl_getcontext"
---

# gl_getcontext(3) - Linux man page

## Name

gl_getcontext, currentcontext - get the current graphics contents.

## Synopsis

**#include <vgagl.h>**

**void gl_getcontext(GraphicsContext *** *gc* **);**

**extern GraphicsContext** *currentcontext* **;** /* this is already in vgagl.h */

## Description

Save the current context in the structure variable *gc* .

You can also get the current context from the global variable *currentcontext* ;

However, simply access single elements in this structure with the macros given in ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* but do not copy *currentcontext* in another structure. This is because the size of the structure might change and your program does not know it when it will be linked dynamically to future svgalib versions.

Instead use ***[gl_allocatecontext](https://linux.die.net/man/3/gl_allocatecontext)** (3)* to allocate such a structure, fill it with **gl_getcontext** and release it with ***[free](https://linux.die.net/man/3/free)** (3)* after usage.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***svgalib.conf** (5)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***testgl** (1)* , ***plane** (1)* , ***wrapdemo** (1)* , ***[gl_allocatecontext](https://linux.die.net/man/3/gl_allocatecontext)** (3)* , ***[gl_copyboxfromcontext](https://linux.die.net/man/3/gl_copyboxfromcontext)** (3)* , ***[gl_copyboxtocontext](https://linux.die.net/man/3/gl_copyboxtocontext)** (3)* , ***[gl_freecontext](https://linux.die.net/man/3/gl_freecontext)** (3)* , ***[gl_setcontext](https://linux.die.net/man/3/gl_setcontext)** (3)* , ***[gl_setcontextheight](https://linux.die.net/man/3/gl_setcontextheight)** (3)* , ***[gl_setcontextvga](https://linux.die.net/man/3/gl_setcontextvga)** (3)* , ***[gl_setcontextvgavirtual](https://linux.die.net/man/3/gl_setcontextvgavirtual)** (3)* , ***[gl_setcontextvirtual](https://linux.die.net/man/3/gl_setcontextvirtual)** (3)* , ***[gl_setcontextwidth](https://linux.die.net/man/3/gl_setcontextwidth)** (3)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEJUGpCQWJrKfEpTPfNAg_o&pixel=true) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)