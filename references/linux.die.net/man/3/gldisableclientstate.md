---
title: gldisableclientstate(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/gldisableclientstate"
---

# gldisableclientstate(3) - Linux man page

## Name

**glEnableClientState, glDisableClientState** - enable or disable client-side capability

## C Specification

void **glEnableClientState** ( GLenum cap); *1.1* )

## Parameters

*1.1*

Specifies the capability to enable. Symbolic constants **GL_COLOR_ARRAY** , **GL_EDGE_FLAG_ARRAY** , **GL_INDEX_ARRAY** , **GL_NORMAL_ARRAY** , **GL_TEXTURE_COORD_ARRAY** , and **GL_VERTEX_ARRAY** are accepted.

## C Specification

void **glDisableClientState** ( GLenum cap); *1.1* )

## Parameters

*1.1*

Specifies the capability to disable.

## Description

**glEnableClientState** and **glDisableClientState** enable or disable individual client-side capabilities. By default, all client-side capabilities are disabled. Both **glEnableClientState** and **glDisableClientState** take a single argument, *1.1* , which can assume one of the following values:

**GL_COLOR_ARRAY**

If enabled, the color array is enabled for writing and used during rendering when **glArrayElement** , **glDrawArrays** , **glDrawElement** , or **glDrawRangeElements** is called. See **glColorPointer** .

**GL_EDGE_FLAG_ARRAY**

If enabled, the edge flag array is enabled for writing and used during rendering when **glArrayElement** , **glDrawArrays** , **glDrawElement** , or **glDrawRangeElements** is called. See **glEdgeFlagPointer** .

**GL_INDEX_ARRAY**

If enabled, the index array is enabled for writing and used during rendering when **glArrayElement** , **glDrawArrays** , **glDrawElement** , or **glDrawRangeElements** is called. See **glIndexPointer** .

**GL_NORMAL_ARRAY**

If enabled, the normal array is enabled for writing and used during rendering when **glArrayElement** , **glDrawArrays** , **glDrawElement** , or **glDrawRangeElements** is called. See **glNormalPointer** .

**GL_TEXTURE_COORD_ARRAY**

If enabled, the texture coordinate array is enabled for writing and used during rendering when **glArrayElement** , **glDrawArrays** , **glDrawElement** , or **glDrawRangeElements** is called. See **glTexCoordPointer** .

**GL_VERTEX_ARRAY**

If enabled, the vertex array is enabled for writing and used during rendering when **glArrayElement** , **glDrawArrays** , **glDrawElement** , or **glDrawRangeElements** is called. See **glVertexPointer** .

## Notes

**glEnableClientState** is available only if the GL version is 1.1 or greater.

If **GL_ARB_multitexture** is supported, enabling and disabling **GL_TEXTURE_COORD_ARRAY** affects the active client texture unit. The active client texture unit is controlled with **glClientActiveTextureARB** .

## Errors

**GL_INVALID_ENUM** is generated if *1.1* is not an accepted value.

**glEnableClientState** is not allowed between the execution of **glBegin** and the corresponding **glEnd** , but an error may or may not be generated. If no error is generated, the behavior is undefined.

## See Also

****glArrayElement** (3G)** , ****glClientActiveTextureARB** (3G)** , ****glColorPointer** (3G)** , ****glDrawArrays** (3G)** , ****glDrawElements** (3G)** , ****glEdgeFlagPointer** (3G)** , ****glEnable** (3G)** , ****glGetPointerv** (3G)** , ****glIndexPointer** (3G)** , ****glInterleavedArrays** (3G)** , ****glNormalPointer** (3G)** , ****glTexCoordPointer** (3G)** , ****glVertexPointer** (3G)**

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENVZb6pFSt9ZS6CivVjcVa8&pixel=true) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)