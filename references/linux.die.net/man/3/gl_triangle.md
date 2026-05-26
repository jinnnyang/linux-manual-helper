---
title: gl_triangle(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/gl_triangle"
---

# gl_triangle(3) - Linux man page

## Name

gl_triangle - draw a triangle with interpolated colors

## Synopsis

**#include <triangle.h>**

**void gl_triangle(int** *x0* **, int** *y0* **, int** *z0* **, int** *x1* **, int** *y1* **, int** *z1* **, int** *x2* **, int** *y2* **, int** *z2* **, int** *bf* **);**

## Description

Draws a triangle between the three points 0, 1 and 2.

*z0* , *z1* and *z2* are the colors at those points. Hence, if you set the palette to a grayscale, the triangle will have an interpolated gray shade.

If you are using more than 8 bit color, the *z* values will be interpreted as an index to a lookup table of at most 4096 entries long. Each entry is of type **long** .

You can set the entries with the function ***[gl_trisetcolorlookup](https://linux.die.net/man/3/gl_trisetcolorlookup)** (3)* .

The *bf* value is used to tell the routine not to draw the triangle if it is facing the other way. *bf* tells which way the triangle should be facing to be drawn. since you will more than likely require both combinations.

*bf* **= 0** disables drawing when the points are arranged clockwise, *bf* **= 1** disables drawing when the points are arranged counter clockwise. *bf* **= -1** will probably always draw the triangle.

Beware, these functions are not a direct part of the svgalib library. Instead their source is part of svgalib and can be found in the *threeDkit/* subdirectory of the original svgalib distribution. However, it is not installed in the system by default, s.t. it is unclear where you can find it if your svgalib was installed by some linux distribution.

In case of any such problem, simply get an svgalib distribution from the net. Yo don't need to install it. Just **make** in the *threeDkit/* subdirectory. As of this writing, *svgalib-1.2.12.tar.gz* is the latest version and can be retrieved by ftp from *sunsite.unc.edu* at */pub/Linux/libs/graphics* and *tsx-11.mit.edu* at */pub/linux/sources/libs* which will most probably be mirrored by a site close to you.

The functions are defined in the *tri.o* and *triangl.o* files (or their resp. sources) which you must link to your program.

## See Also

***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***[gl_striangle](https://linux.die.net/man/3/gl_striangle)** (3)* , ***[gl_swtriangle](https://linux.die.net/man/3/gl_swtriangle)** (3)* , ***[gl_trigetcolorlookup](https://linux.die.net/man/3/gl_trigetcolorlookup)** (3)* , ***[gl_trisetcolorlookup](https://linux.die.net/man/3/gl_trisetcolorlookup)** (3)* , ***[gl_trisetdrawpoint](https://linux.die.net/man/3/gl_trisetdrawpoint)** (3)* , ***[gl_wtriangle](https://linux.die.net/man/3/gl_wtriangle)** (3)* , ***[plane](https://linux.die.net/man/6/plane)** (6)* , ***[wrapdemo](https://linux.die.net/man/6/wrapdemo)** (6)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The demos, the initial documentation and the whole threedkit stuff was done by Paul Sheer <[psheer@icon.co.za](mailto:psheer@icon.co.za)>.

Paper mail:

> Paul Sheer  
> P O BOX 890507  
> Lyndhurst  
> Johannesburg 2106  
> South Africa

Donations (by check or postal order) will be appreciated and will encourage further development of this software. However this is strictly on a voluntary basis where this software falls under the GNU LIBRARY GENERAL PUBLIC LICENSE.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBCHhkkRxAkPx7dmWOA-Kr4&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSVTAZa6Pi4ARDeC4ZY9o5lsMTHxBWbzYkd2vq9zr-wKF7twgTWpZFRc0CrOs2JphQPuuzDb31MlOlJdZ-Eu0bMDu_1vg)