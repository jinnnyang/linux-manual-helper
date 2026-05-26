---
title: "gl_font8x8(3): packed 8x8 pixel font - Linux man pagetemu"
source: "https://linux.die.net/man/3/gl_font8x8"
---

# gl_font8x8(3) - Linux man page

## Name

gl_font8x8 - a packed 8x8 pixel font

## Synopsis

**#include <vgagl.h>**

**extern unsigned char *** *gl_font8x8* **;**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEJUGpCQWJrKfEpTPfNAg_o&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) *gl_font8x8* contains a packed pixel font with 8x8 pixels per character which you can use in your **vgagl** programs. Before you can use it, you might need to expand it with ***[gl_expandfont](https://linux.die.net/man/3/gl_expandfont)** (3)* , though.

It is possible to use non expanded fonts (but it is slower) when the **FONT_COMPRESSED *gl_setwritemode*** *(3)* flag is set.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***svgalib.conf** (5)* , ***testgl** (1)* , ***[gl_colorfont](https://linux.die.net/man/3/gl_colorfont)** (3)* , ***[gl_expandfont](https://linux.die.net/man/3/gl_expandfont)** (3)* , ***[gl_setfont](https://linux.die.net/man/3/gl_setfont)** (3)* , ***[gl_setfontcolors](https://linux.die.net/man/3/gl_setfontcolors)** (3)* , ***[gl_setwritemode](https://linux.die.net/man/3/gl_setwritemode)** (3)* , ***[gl_write](https://linux.die.net/man/3/gl_write)** (3)* , ***[gl_writen](https://linux.die.net/man/3/gl_writen)** (3)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[gl_printf](https://linux.die.net/man/3/gl_printf)** (3)