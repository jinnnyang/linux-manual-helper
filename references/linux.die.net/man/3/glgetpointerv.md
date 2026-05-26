---
title: glgetpointerv(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/glgetpointerv"
---

# glgetpointerv(3) - Linux man page

## Name

**glGetPointerv** - return the address of the specified pointer

## C Specification

void **glGetPointerv** ( GLenum *pname* ,

void ***params* )

## Parameters

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGOXbD7FOc_Vp8oOtnXywao&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

*pname*

Specifies the array or buffer pointer to be returned. Symbolic constants **GL_COLOR_ARRAY_POINTER** , **GL_EDGE_FLAG_ARRAY_POINTER** , **GL_FEEDBACK_BUFFER_POINTER** , **GL_INDEX_ARRAY_POINTER** , **GL_NORMAL_ARRAY_POINTER** , **GL_TEXTURE_COORD_ARRAY_POINTER** , **GL_SELECTION_BUFFER_POINTER** , and **GL_VERTEX_ARRAY_POINTER** are accepted.

*params*

Returns the pointer value specified by *pname* .

## Description

**glGetPointerv** returns pointer information. *pname* is a symbolic constant indicating the pointer to be returned, and *params* is a pointer to a location in which to place the returned data.

## Notes

**glGetPointerv** is available only if the GL version is 1.1 or greater.

The pointers are all client-side state.

The initial value for each pointer is 0.

When the **GL_ARB_multitexture** extension is supported, querying the **GL_TEXTURE_COORD_ARRAY_POINTER** returns the value for the active client texture unit.

## Errors

**GL_INVALID_ENUM** is generated if *pname* is not an accepted value.

## See Also

****glArrayElement** (3G)** , ****glClientActiveTextureARB** (3G)** , ****glColorPointer** (3G)** , ****glDrawArrays** (3G)** , ****glEdgeFlagPointer** (3G)** , ****glFeedbackBuffer** (3G)** , ****glIndexPointer** (3G)** , ****glInterleavedArrays** (3G)** , ****glNormalPointer** (3G)** , ****glSelectBuffer** (3G)** , ****glTexCoordPointer** (3G)** , ****glVertexPointer** (3G)**