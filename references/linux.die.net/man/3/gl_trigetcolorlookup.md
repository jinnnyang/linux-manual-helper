---
title: "gl_trigetcolorlookup(3): manages color lookup - Linux man pagetemu"
source: "https://linux.die.net/man/3/gl_trigetcolorlookup"
---

# gl_trigetcolorlookup(3) - Linux man page

## Name

gl_trisetcolorlookup, gl_trigetcolorlookup - manages a color lookup

table for shadowing

## Synopsis

**#include <triangle.h>**

**void gl_trisetcolorlookup(int** *i* **, long** *color* **);**  
**long gl_trigetcolorlookup(int** *i* **);**

## Description

**gl_trisetcolorlookup** sets the color of an index *i* in the table used in more than 256 color modes to interpolate tables.

Note that it is your responsibility to set all the intermediate color values.

You can use this function to create the index table, but remember not to let *i* go over 4096.

**gl_trigetcolorlookup** retrieves a previously set value from the table.

Beware, these functions are not a direct part of the svgalib library. Instead their source is part of svgalib and can be found in the *threeDkit/* subdirectory of the original svgalib distribution. However, it is not installed in the system by default, s.t. it is unclear where you can find it if your svgalib was installed by some linux distribution.

In case of any such problem, simply get an svgalib distribution from the net. Yo don't need to install it. Just **make** in the *threeDkit/* subdirectory. As of this writing, *svgalib-1.2.12.tar.gz* is the latest version and can be retrieved by ftp from *sunsite.unc.edu* at */pub/Linux/libs/graphics* and *tsx-11.mit.edu* at */pub/linux/sources/libs* which will most probably be mirrored by a site close to you.

The functions are defined in the *tri.o* and *triangl.o* files (or their resp. sources) which you must link to your program.

## See Also

***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***[gl_striangle](https://linux.die.net/man/3/gl_striangle)** (3)* , ***[gl_swtriangle](https://linux.die.net/man/3/gl_swtriangle)** (3)* , ***[gl_triangle](https://linux.die.net/man/3/gl_triangle)** (3)* , ***[gl_trisetdrawpoint](https://linux.die.net/man/3/gl_trisetdrawpoint)** (3)* , ***[gl_wtriangle](https://linux.die.net/man/3/gl_wtriangle)** (3)* , ***[plane](https://linux.die.net/man/6/plane)** (6)* , ***[wrapdemo](https://linux.die.net/man/6/wrapdemo)** (6)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The demos, the initial documentation and the whole threedkit stuff was done by Paul Sheer <[psheer@icon.co.za](mailto:psheer@icon.co.za)>.

Paper mail:

> Paul Sheer  
> P O BOX 890507  
> Lyndhurst  
> Johannesburg 2106  
> South Africa

Donations (by check or postal order) will be appreciated and will encourage further development of this software. However this is strictly on a voluntary basis where this software falls under the GNU LIBRARY GENERAL PUBLIC LICENSE.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBCHhkkRxAkPx7dmWOA-Kr4&pixel=true) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT67eBkRM3obS_OnGtHYCoDQ6NidN3XZfSlAxii0L_w8lKx-X4nDyYfu4_AclfjYjGByQwTOkuHBAWkZP1oaOoBPtxhRw)