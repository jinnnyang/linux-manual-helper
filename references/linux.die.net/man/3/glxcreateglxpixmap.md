---
title: glxcreateglxpixmap(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/glxcreateglxpixmap"
---

# glxcreateglxpixmap(3) - Linux man page

## Name

glXCreateGLXPixmap - create an off-screen GLX rendering area

## C Specification

GLXPixmap **glXCreateGLXPixmap** ( Display **dpy* ,

XVisualInfo **vis* ,

Pixmap *pixmap* )

## Parameters

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEOBo_bBMJO-mCJL8ZyCHEKU&pixel=true) ![https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/9f0e96a4-7bcc-4ed2-bf8d-0dd4cbbec032.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/9f0e96a4-7bcc-4ed2-bf8d-0dd4cbbec032.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f68c29e0-546f-47aa-9ea2-e213f1676f10.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f68c29e0-546f-47aa-9ea2-e213f1676f10.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

*dpy*

Specifies the connection to the X server.

*vis*

Specifies the visual that defines the structure of the rendering area. It is a pointer to an **XVisualInfo** structure, not a visual ID or a pointer to a **Visual** .

*pixmap*

Specifies the X pixmap that will be used as the front left color buffer of the off-screen rendering area.

## Description

**glXCreateGLXPixmap** creates an off-screen rendering area and returns its XID. Any GLX rendering context that was created with respect to *vis* can be used to render into this off-screen area. Use **glXMakeCurrent** to associate the rendering area with a GLX rendering context.

The X pixmap identified by *pixmap* is used as the front left buffer of the resulting off-screen rendering area. All other buffers specified by *vis* , including color buffers other than the front left buffer, are created without externally visible names. GLX pixmaps with double-buffering are supported. However, **glXSwapBuffers** is ignored by these pixmaps.

Some implementations may not support GLX pixmaps with direct rendering contexts.

## Notes

**XVisualInfo** is defined in *Xutil.h.* It is a structure that includes *visual* , *visualID* , *screen* , and *depth* elements.

## Errors

**BadMatch** is generated if the depth of *pixmap* does not match the depth value reported by core X11 for *vis* , or if *pixmap* was not created with respect to the same screen as *vis* .

**BadValue** is generated if *vis* is not a valid XVisualInfo pointer (for example, if a particular GLX implementation does not support this visual).

**BadPixmap** is generated if *pixmap* is not a valid pixmap.

**BadAlloc** is generated if the server cannot allocate the GLX pixmap.

## See Also

**glXCreateContext** , **glXIsDirect** , **glXMakeCurrent**