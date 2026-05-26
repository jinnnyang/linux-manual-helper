---
title: displaywidthmm(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/displaywidthmm"
---

# displaywidthmm(3) - Linux man page

## Name

ImageByteOrder, BitmapBitOrder, BitmapPad, BitmapUnit, DisplayHeight, DisplayHeightMM, DisplayWidth, DisplayWidthMM, XListPixmapFormats, XPixmapFormatValues - image format functions and macros

## Syntax

XPixmapFormatValues *XListPixmapFormats(Display * *display* , int * *count_return* );

int ImageByteOrder(Display * *display* );
int BitmapBitOrder(Display * *display* );
int BitmapPad(Display * *display* );
int BitmapUnit(Display * *display* );
int DisplayHeight(Display * *display* , int *screen_number* );
int DisplayHeightMM(Display * *display* , int *screen_number* );
int DisplayWidth(Display * *display* , int *screen_number* );
int DisplayWidthMM(Display * *display* , int *screen_number* );

## Arguments

*display*

Specifies the connection to the X server.
*count_return*
: Returns the number of pixmap formats that are supported by the display.

*screen_number*
: Specifies the appropriate screen number on the host server.

## Description

The *XListPixmapFormats* function returns an array of *XPixmapFormatValues* structures that describe the types of Z format images supported by the specified display. If insufficient memory is available, *XListPixmapFormats* returns NULL. To free the allocated storage for the *XPixmapFormatValues* structures, use *XFree* .

The *ImageByteOrder* macro specifies the required byte order for images for each scanline unit in XY format (bitmap) or for each pixel value in Z format.

The *BitmapBitOrder* macro returns *LSBFirst* or *MSBFirst* to indicate whether the leftmost bit in the bitmap as displayed on the screen is the least or most significant bit in the unit.

The *BitmapPad* macro returns the number of bits that each scanline must be padded.

The *BitmapUnit* macro returns the size of a bitmap's scanline unit in bits.

The *DisplayHeight* macro returns the height of the specified screen in pixels.

The *DisplayHeightMM* macro returns the height of the specified screen in millimeters.

The *DisplayWidth* macro returns the width of the screen in pixels.

The *DisplayWidthMM* macro returns the width of the specified screen in millimeters.

## Structures

The *XPixmapFormatValues* structure provides an interface to the pixmap format information that is returned at the time of a connection setup. It contains:

```
typedef struct {
```

int depth;

int bits_per_pixel;

int scanline_pad;

} XPixmapFormatValues;

## See Also

**[allplanes](https://linux.die.net/man/3/allplanes)** (3), **[blackpixelofscreen](https://linux.die.net/man/3/blackpixelofscreen)** (3), **[iscursorkey](https://linux.die.net/man/3/iscursorkey)** (3), **[xfree](https://linux.die.net/man/3/xfree)** (3) *  
Xlib - C Language X Interface*

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEO2VKrbpQhAUWJ3z_1jtt1Y&pixel=true) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)