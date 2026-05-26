---
title: gl_swtriangle(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/gl_swtriangle"
---

# gl_swtriangle(3) - Linux man page

## Name

gl_swtriangle - draw a solid pixmap mapped on a triangle

## Synopsis

**#include <triangle.h>**

**typedef struct {**  
**unsigned char *** *bitmap1* **;**  
**unsigned char *** *bitmap2* **;**  
**int** *bf* **;**  
**}** *TD_tridata* **;**

**void gl_swtriangle(int** *x0* **, int** *y0* **, int** *xd0* **, int** *yd0* **, int** *x1* **, int** *y1* **, int** *xd1* **, int** *yd1* **, int** *x2* **, int** *y2* **, int** *xd2* **, int** *yd2* **, int** *c* **, TD_tridata *** *tri* **);**

## Description

Draws a triangle at points 0, 1, 2 by mapping the pixmaps defined in the **TD_triangle** structure into the triangle.

The *xd* and *yd* values represent the triangle on the bitmap and the *x* and *y* values represent the triangle on the screen.

*bitmap1* defines the back side of the triangle, *bitmap2* the front.

The *bf* value is used to tell the routine to draw the backside if it is facing the other way. *bf* tells which way the triangle should be facing to show the front, since you will more than likely require both combinations.

*bf* **= 2** defines the back to be drawn when the points are arranged clockwise, *bf* **= 3** defines the back to be drawn when the points are arranged counter clockwise, *bf* **= -1** will probably always draw the front.

Beware, these functions are not a direct part of the svgalib library. Instead their source is part of svgalib and can be found in the *threeDkit/* subdirectory of the original svgalib distribution. However, it is not installed in the system by default, s.t. it is unclear where you can find it if your svgalib was installed by some linux distribution.

In case of any such problem, simply get an svgalib distribution from the net. Yo don't need to install it. Just **make** in the *threeDkit/* subdirectory. As of this writing, *svgalib-1.2.12.tar.gz* is the latest version and can be retrieved by ftp from *sunsite.unc.edu* at */pub/Linux/libs/graphics* and *tsx-11.mit.edu* at */pub/linux/sources/libs* which will most probably be mirrored by a site close to you.

The functions are defined in the *tri.o* and *triangl.o* files (or their resp. sources) which you must link to your program.

## See Also

***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***[gl_striangle](https://linux.die.net/man/3/gl_striangle)** (3)* , ***[gl_wtriangle](https://linux.die.net/man/3/gl_wtriangle)** (3)* , ***[gl_triangle](https://linux.die.net/man/3/gl_triangle)** (3)* , ***[gl_trigetcolorlookup](https://linux.die.net/man/3/gl_trigetcolorlookup)** (3)* , ***[gl_trisetcolorlookup](https://linux.die.net/man/3/gl_trisetcolorlookup)** (3)* , ***[gl_trisetdrawpoint](https://linux.die.net/man/3/gl_trisetdrawpoint)** (3)* , ***[plane](https://linux.die.net/man/6/plane)** (6)* , ***[wrapdemo](https://linux.die.net/man/6/wrapdemo)** (6)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The demos, the initial documentation and the whole threedkit stuff was done by Paul Sheer <[psheer@icon.co.za](mailto:psheer@icon.co.za)>.

Paper mail:

> Paul Sheer  
> P O BOX 890507  
> Lyndhurst  
> Johannesburg 2106  
> South Africa

Donations (by check or postal order) will be appreciated and will encourage further development of this software. However this is strictly on a voluntary basis where this software falls under the GNU LIBRARY GENERAL PUBLIC LICENSE.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBCHhkkRxAkPx7dmWOA-Kr4&pixel=true) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTgEIPr5lvhYIGbhuMfaoYLKfbcixb1dsT7wigR5bN29SQcFeEonHLN8WSQ_Xd98qlOC-QB8gW6bT2TioFNMN2Zx9Blyg)