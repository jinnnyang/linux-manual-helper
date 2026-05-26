---
title: displayheightmm(3) - Linux man pagetemutemu
source: "https://linux.die.net/man/3/displayheightmm"
---

# displayheightmm(3) - Linux man page

## Name

ImageByteOrder, BitmapBitOrder, BitmapPad, BitmapUnit, DisplayHeight, DisplayHeightMM, DisplayWidth, DisplayWidthMM, XListPixmapFormats, XPixmapFormatValues - image format functions and macros

## Syntax

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEO2VKrbpQhAUWJ3z_1jtt1Y&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR8dn57XzTCjvWDbAEZ83hiLCWj1nfrYorBudxfKFrnxamGjela8wPx0Yv6dWAadGPg-ej3dpL_X2ObGkw71u1A1lv9nQ)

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEO2VKrbpQhAUWJ3z_1jtt1Y&pixel=true) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQTSQo8rUwrrf5mY8SbzCF_JIHPGbngiTgItHJVUEiXvWx04E9PjDSXXKByERr3ETE-Kub2xwyha90IPQvzr3-tePWO7g)