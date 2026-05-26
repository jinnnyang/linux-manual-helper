---
title: "im_region_local(3): attach data to region - Linux man page"
source: "https://linux.die.net/man/3/im_region_local"
---

# im_region_local(3) - Linux man page

## Name

im_region_local, im_region_image, im_region_region, im_region_position, im_region_equalsregion - attach data to region

## Synopsis

**#include <vips/vips.h>**  
**#include <vips/region.h>**

int im_region_local( reg, r )  
REGION *reg;  
Rect *r;

int im_region_image( reg, r )  
REGION *reg;  
Rect *r;

int im_region_region( reg, treg, r, x, y )  
REGION *reg, treg;  
Rect *r;  
int x, y;

int im_region_position( reg, x, y )  
REGION *reg;  
int x, y;

int im_region_equalsregion( REGION *reg1, REGION *reg2 )

## Description

These functions are used to say where exactly input from or output to a region goes. Briefly, ***im_region_local** (3)* gives a region its own piece of local storage, ***[im_region_image](https://linux.die.net/man/3/im_region_image)** (3)* links the region to an image, and ***[im_region_region](https://linux.die.net/man/3/im_region_region)** (3)* links the region to another region.

***[im_region_region](https://linux.die.net/man/3/im_region_region)** (3)* is the most powerful of the three --- you can use it to avoid copy operations. See the source for ***[im_extract](https://linux.die.net/man/3/im_extract)** (3)* , ***[im_insert](https://linux.die.net/man/3/im_insert)** (3)* , ***[im_copy](https://linux.die.net/man/3/im_copy)** (3)* , ***[im_embed](https://linux.die.net/man/3/im_embed)** (3)* , and ***[im_lrmerge](https://linux.die.net/man/3/im_lrmerge)** (3)* for examples of its use, and see also ***im_prepare_copy** (3)* and the VIPS Library Programmers' Guide.

***im_region_local** (3)* clips Rect r against the size of the image upon which reg is defined, then allocates enough local memory for the region to be able to hold all of the pels still inside r.

Memory that has been allocated to a region is freed only when the region is destroyed, or when a later call to ***im_region_local** (3)* asks for more pels than can be fitted into the initial piece. So ... ***[malloc](https://linux.die.net/man/3/malloc)** (3)* is not called often.

***im_region_local** (3)* is called by ***[im_prepare](https://linux.die.net/man/3/im_prepare)** (3)* just before it calls the user generate function.

***[im_region_image](https://linux.die.net/man/3/im_region_image)** (3)* attaches reg to the image on which it was defined. The image has to be SETBUF, MMAPIN or MMAPINRW --- ie., the type make by ***[im_incheck](https://linux.die.net/man/3/im_incheck)** (3)* .

***[im_region_region](https://linux.die.net/man/3/im_region_region)** (3)* redirects reg to treg. treg can be defined on another image. r is clipped against the size of reg's image, and against treg->valid. treg has to have pel data associated with it (ie. memory local to treg, memory that is part of the image on which treg is defined, or even memory from a third region), and the pel data has to be in a form which is compatible with reg, ie. BandFmt and Bands must be the same.

r becomes the valid field in reg, (x,y) is the top left-hand corner of the area in treg to which valid is mapped.

***[im_region_position](https://linux.die.net/man/3/im_region_position)** (3)* changes reg->valid, so that reg->valid.left == x and reg->valid.top == y. width and height are clipped against the size of the image. If x < 0 or y < 0 or the clipped rect has zero width or height, the call fails.

This function affects the way that pels are addressed by the ***[im_region_addr](https://linux.die.net/man/3/im_region_addr)** (3)* macro. It does not affect the pels themselves! It has the effect of moving the area of pels a region represents. This call is used by ***[im_extract](https://linux.die.net/man/3/im_extract)** (3)* .

***im_region_equalsregion** (3)* tests for reg1 and reg2 are identical, ie.:

IM_REGION_ADDR( reg1, x, y ) ==  
IM_REGION_ADDR( reg2, x, y ) &&  
*IM_REGION_ADDR( reg1, x, y ) ==  
*IM_REGION_ADDR( reg2, x, y )

It is used internally by VIPS, but may be useful to applications.

## Return Value

All int-valued functions return zero on success and non-zero on error.

## Copyright

National Gallery, 1993

## See Also

'VIPS Library Programmers' Guide,' in accompanying documentation.

## Author

J. Cupitt - 23/7/93