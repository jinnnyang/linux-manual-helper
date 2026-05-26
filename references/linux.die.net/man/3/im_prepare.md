---
title: "im_prepare(3): fill region with data - Linux man page"
source: "https://linux.die.net/man/3/im_prepare"
---

# im_prepare(3) - Linux man page

## Name

im_prepare, im_prepare_to - fill region with data

## Synopsis

**#include <vips/vips.h>**  
**#include <vips/region.h>**

int im_prepare( reg, r )  
REGION *reg;  
Rect *r;

int im_prepare_to( reg, dest, r, x, y )  
REGION *reg, *dest;  
Rect *r;  
int x, y;

int im_prepare_many( reg, r )  
REGION **reg;  
Rect *r;

## Description

*****im_prepare** (3)*** fills region reg with pels covering the area inside r.

r is expected to lie within the image on which reg was defined; if it does not it will be clipped against the size of the image. Consequence: if

im_prepare( reg, r )

succeeds, VIPS guarantees that pels within reg->valid may be read from reg with *****[im_region_addr](https://linux.die.net/man/3/im_region_addr)** (3)*** **.** It does not guarantee that you may read all of r!

The action taken by ***im_prepare** (3)* depends upon the image descriptor on which reg was defined:

PARTIAL: The area requested is clipped against the edges of the image, local memory is attached to reg with *****[im_region_buffer](https://linux.die.net/man/3/im_region_buffer)** (3)*** and that area requested from the image's generate function, see *****[im_generate](https://linux.die.net/man/3/im_generate)** (3)*** **.** If necessary, a new sequence is started.

SETBUF: MMAPIN: MMAPINRW: The area defined by r is clipped against the edges of the image, and that area attached to reg.

*****im_prepare_to** (3)*** is very like *****im_prepare** (3)*** **,** but rather than writing pixels to local memory on reg (or attaching reg to some other piece of memory), it instead writes pixels into the region dest at position x, y. The parameters dest, r, x, y behave in the same way as the paramaters to *****[im_region_region](https://linux.die.net/man/3/im_region_region)** (3)*** **.**

Effectively, it's just like *****im_prepare** (3)*** followed by a copy operation. Except that the copy will be skipped when possible.

This call is used by (among others) *****[im_generate](https://linux.die.net/man/3/im_generate)** (3)*** to make operations output to disc buffers, and by *****[im_embed](https://linux.die.net/man/3/im_embed)** (3)*** to get images written inside larger images.

*****im_prepare_many** (3)*** prepares the same Rect on a NULL terminated array of REGION pointers, as returned by *****[im_start_many](https://linux.die.net/man/3/im_start_many)** (3)*** .

## Return Value

The function returns 0 on success and non-zero on error.

## See Also

***[im_generate](https://linux.die.net/man/3/im_generate)** (3)* , ***[im_open](https://linux.die.net/man/3/im_open)** (3)* .

## Copyright

National Gallery

## Author

J. Cupitt - 23/7/93

## Referenced By

**[im_cache](https://linux.die.net/man/3/im_cache)** (3), **[im_demand_hint_array](https://linux.die.net/man/3/im_demand_hint_array)** (3), **[im_invalidate](https://linux.die.net/man/3/im_invalidate)** (3), **[im_rect_intersectrect](https://linux.die.net/man/3/im_rect_intersectrect)** (3), **[im_region_create](https://linux.die.net/man/3/im_region_create)** (3), **[im_region_local](https://linux.die.net/man/3/im_region_local)** (3), **[im_region_position](https://linux.die.net/man/3/im_region_position)** (3), **[im_start_one](https://linux.die.net/man/3/im_start_one)** (3), **[im_tile_cache](https://linux.die.net/man/3/im_tile_cache)** (3)