---
title: glgetpolygonstipple(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/glgetpolygonstipple"
---

# glgetpolygonstipple(3) - Linux man page

## Name

**glGetPolygonStipple** - return the polygon stipple pattern

## C Specification

void **glGetPolygonStipple** ( GLubyte **mask* )

## Parameters

*mask*

Returns the stipple pattern. The initial value is all 1's.

## Description

**glGetPolygonStipple** returns to *mask* a $32 ~times~ 32$ polygon stipple pattern. The pattern is packed into memory as if **glReadPixels** with both *height* and *width* of 32, *type* of **GL_BITMAP** , and *format* of **GL_COLOR_INDEX** were called, and the stipple pattern were stored in an internal $32 ~times~ 32$ color index buffer. Unlike **glReadPixels** , however, pixel transfer operations (shift, offset, pixel map) are not applied to the returned stipple image.

## Notes

If an error is generated, no change is made to the contents of *mask* .

## Errors

**GL_INVALID_OPERATION** is generated if **glGetPolygonStipple** is executed between the execution of **glBegin** and the corresponding execution of **glEnd** .

## See Also

****glPixelStore** (3G)** , ****glPixelTransfer** (3G)** , ****glPolygonStipple** (3G)** , ****glReadPixels** (3G)**

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGOXbD7FOc_Vp8oOtnXywao&pixel=true) ![https://img.kwcdn.com/product/open/2024-03-25/1711335992085-a5bc0e77c0314067ae86d894fb71e50b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-03-25/1711335992085-a5bc0e77c0314067ae86d894fb71e50b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)