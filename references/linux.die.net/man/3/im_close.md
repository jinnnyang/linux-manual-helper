---
title: "im_close(3): close image descriptor - Linux man page"
source: "https://linux.die.net/man/3/im_close"
---

# im_close(3) - Linux man page

## Name

im_close - close an image descriptor

## Synopsis

#include <vips/vips.h>

int im_close(image)  
IMAGE *image;

## Description

***im_close** (3)* frees all the resources attached to the image descriptor. This may involve closing files, freeing memory buffers, triggering close callback lists, unmapping files, freeing regions, and so on. If all this succeeds, then the function returns zero. If something goes wrong, the function returns non-zero and sets ***im_errormsg** (3)* . If ***im_close** (3)* fails, the image descriptor is left in an undefined state.

In the case that the image descriptor corresponds to a file opened by ***[im_openout](https://linux.die.net/man/3/im_openout)** (3)* that has been written to, the function sets an output description file as follows: If the output image filename is terminated with ".v", the string held by the Hist member of the image descriptor is copied to a corresponding file ending with ".desc" in the same directory. In all other cases, an output .desc file is not created.

If a NULL pointer is passed to ***im_close** (3)* , it returns successfully immediately.

## Return Value

The function returns 0 on success and -1 on error.

## Copyright

N. Dessipris, K. Martinez, J. Cupitt

## See Also

***[im_mmapin](https://linux.die.net/man/3/im_mmapin)** (3)* , ***im_openin** (3)* , ***[im_openout](https://linux.die.net/man/3/im_openout)** (3)* , ***[im_setbuf](https://linux.die.net/man/3/im_setbuf)** (3)* , ***[im_open](https://linux.die.net/man/3/im_open)** (3)* , ***[im_incheck](https://linux.die.net/man/3/im_incheck)** (3)* , ***[im_pincheck](https://linux.die.net/man/3/im_pincheck)** (3)* .

## Author

N. Dessipris - 11/04/1990

## Referenced By

**[im_add_eval_callback](https://linux.die.net/man/3/im_add_eval_callback)** (3), **[im_header_get_type](https://linux.die.net/man/3/im_header_get_type)** (3), **[im_init](https://linux.die.net/man/3/im_init)** (3), **[im_mmapinrw](https://linux.die.net/man/3/im_mmapinrw)** (3), **[im_partial](https://linux.die.net/man/3/im_partial)** (3)