---
title: gl_getbox(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/gl_getbox"
---

# gl_getbox(3) - Linux man page

## Name

gl_getbox - copy a rectangular pixmap from the screen to a buffer

## Synopsis

**#include <vgagl.h>**

**void gl_getbox(int** *x* **, int** *y* **, int** *w* **, int** *h* **, void *** *dp* **);**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEJUGpCQWJrKfEpTPfNAg_o&pixel=true) ![https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) Copy a rectangular bitmap at position ( *x* , *y* ) with size ( *w* , *h* ) from the screen to a buffer *dp* .

Pixmaps are in row-major order. The destination pixmap has the size *w* * *h* * **BYTESPERPIXEL** .

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***svgalib.conf** (5)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***testgl** (1)* , ***[gl_compileboxmask](https://linux.die.net/man/3/gl_compileboxmask)** (3)* , ***[gl_compiledboxmasksize](https://linux.die.net/man/3/gl_compiledboxmasksize)** (3)* , ***[gl_copybox](https://linux.die.net/man/3/gl_copybox)** (3)* , ***[gl_copyboxfromcontext](https://linux.die.net/man/3/gl_copyboxfromcontext)** (3)* , ***[gl_copyboxtocontext](https://linux.die.net/man/3/gl_copyboxtocontext)** (3)* , ***[gl_putbox](https://linux.die.net/man/3/gl_putbox)** (3)* , ***[gl_putboxmask](https://linux.die.net/man/3/gl_putboxmask)** (3)* , ***[gl_putboxmaskcompiled](https://linux.die.net/man/3/gl_putboxmaskcompiled)** (3)* , ***[gl_putboxpart](https://linux.die.net/man/3/gl_putboxpart)** (3)* , ***[gl_scalebox](https://linux.die.net/man/3/gl_scalebox)** (3)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[gl_copyscreen](https://linux.die.net/man/3/gl_copyscreen)** (3), **[gl_enablepageflipping](https://linux.die.net/man/3/gl_enablepageflipping)** (3), **[gl_fillbox](https://linux.die.net/man/3/gl_fillbox)** (3), **[gl_getpixel](https://linux.die.net/man/3/gl_getpixel)** (3), **[vga_flip](https://linux.die.net/man/3/vga_flip)** (3)