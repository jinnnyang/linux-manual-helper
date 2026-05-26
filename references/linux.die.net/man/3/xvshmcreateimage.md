---
title: "xvshmcreateimage(3): create XvImage - Linux man page"
source: "https://linux.die.net/man/3/xvshmcreateimage"
---

# xvshmcreateimage(3) - Linux man page

## Name

XvCreateImage, XvShmCreateImage - create an XvImage

## Synopsis

**#include <X11/extensions/Xvlib.h>**

```
XvImage * XvCreateImage (Display *  dpy  , XvPortID   port  ,
                         int   id  , char *  data  ,
                         int   width  , int   height  );

XvImage * XvShmCreateImage (Display *  dpy  , XvPortID   port  ,
                            int   id  , char *  data  ,
                            int   width  , int   height  ,
                            XShmSegmentInfo *  shminfo  );
```

## Arguments

*dpy*

Specifies the connection to the X server.

*port*

Specifies the port the XvImage will be used with.

*id*

Specifies the format of the image to be created by the XvImageFormatValues id.

*data*

Specifies the image data.
*width* , *height*
: Specifies the desired width and height of the image.

## Description

**XvCreateImage** (3) is similar to **[xcreateimage](https://linux.die.net/man/3/xcreateimage)** (3). **XvShmCreateImage** (3) is similar to **[xshmcreateimage](https://linux.die.net/man/3/xshmcreateimage)** (3). The library will allocate the XvImage structure and fill out all fields except for *data* . *Width* and *height* may be enlarged in some YUV formats. The size of the data buffer that needs to be allocated will be given in the *data_size* field in the XvImage. Image data is not allocated by this function. The client may pass a pointer to the preallocated memory as *data* or may allocate the memory and fill in the XvImage structure's data field after the *data_size* field has been filled out by the server. The XvImage structure may be freed by **[xfree](https://linux.die.net/man/3/xfree)** (3). Shared memory segments are attached/detached with **[xshmattach](https://linux.die.net/man/3/xshmattach)** (3)/ **[xshmdetach](https://linux.die.net/man/3/xshmdetach)** (3).

## Return Values

XvImage has the following structure:

typedef struct { int id; int width, height; int data_size; int num_planes; int *pitches; int *offsets; char *data; XPointer obdata; } XvImage;

*id*

A descriptor for the format from the XvImageFormatValues structure returned by **[xvlistimageformats](https://linux.die.net/man/3/xvlistimageformats)** (3).
*width, height*
: The width and height of the image in pixels.

*data_size*
: The size of the data buffer in bytes.

*num_planes*
: The number of image planes.

*pitches*

An array of size *num_planes* indicating the scanline pitch in bytes. Each plane may have a different pitch.

*offsets*

An array of size *num_planes* indicating the byte offset from *data* to the start of each plane.

*data*

A pointer to the start of the data buffer.

*obdata*

A private field for holding SHM info. This field will be set up by the client libraries so the programmer will generally need not be concerned with this field.

## Diagnostics

[XvBadPort]

: Generated if the requested port does not exist.

[XvBadAlloc]
: Generated if the X server was unable to allocate resources required to complete the operation.

[BadMatch]
: Generated if incompatible arguments were supplied, such as a port that isn't capable of displaying XvImages.

## See Also

**[xvlistimageformats](https://linux.die.net/man/3/xvlistimageformats)** (3), **[xcreateimage](https://linux.die.net/man/3/xcreateimage)** (3), **[xshmcreateimage](https://linux.die.net/man/3/xshmcreateimage)** (3), **[xshmattach](https://linux.die.net/man/3/xshmattach)** (3), **[xshmdetach](https://linux.die.net/man/3/xshmdetach)** (3).

## Referenced By

**[xv](https://linux.die.net/man/3/xv)** (3), **[xvshmputimage](https://linux.die.net/man/3/xvshmputimage)** (3)