---
title: "mpe_draw_line(4): Draws line on X11 display - Linux man pagetemu"
source: "https://linux.die.net/man/4/mpe_draw_line"
---

# mpe_draw_line(4) - Linux man page

## Name

MPE_Draw_line - Draws a line on an X11 display

## Synopsis

```
#include "mpe.h"
int MPE_Draw_line( handle, x1, y_1, x2, y_2, color )
MPE_XGraph handle;
int        x1, y_1, x2, y_2;
MPE_Color  color;
```

## Input Parameters

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENlYu7OwdQZBMeBZDepOfbQ&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSMeoqz3k2wQVB10L0DOaiwK_A9Sxm49pIazEmS1Z7C0hbB-iF7NJR3_GkW4C8TvMaDr4v6Sm0_w8vKkTPuQF1Ztn5fSQ)

**handle**

- MPE graphics handle

**x1,y_1**

- pixel position of one end of the line to draw. Coordinates are upper-left origin (standard X11)

**x2,y_2**

- pixel position of the other end of the line to draw. Coordinates are upper-left origin (standard X11)

**color**

- Color **index** value. See *MPE_MakeColorArray* .
By default, the colors *MPE_WHITE* , *MPE_BLACK* , *MPE_RED* , *MPE_YELLOW* , *MPE_GREEN* , *MPE_CYAN* , *MPE_BLUE* , *MPE_MAGENTA* , *MPE_AQUAMARINE* , *MPE_FORESTGREEN* , *MPE_ORANGE* , *MPE_VIOLET* , *MPE_BROWN* , *MPE_PINK* , *MPE_CORAL* and *MPE_GRAY* are defined.

## Notes For Fortran Interface

The Fortran interface to this routine is different from its C counterpart and it has an additional argument, ierr, at the end of the argument list, i.e. the returned function value (the error code) in C interface is returned as the additional argument in Fortran interface. The Fortran interface is invoked with the CALL statement.

All MPI and MPE objects, MPI_Comm, MPE_XGraph and MPE_Color, are of type INTEGER in Fortran.

## Location

mpe_graphics.c