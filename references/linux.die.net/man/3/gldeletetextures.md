---
title: "gldeletetextures(3): delete named textures - Linux man pagetemu"
source: "https://linux.die.net/man/3/gldeletetextures"
---

# gldeletetextures(3) - Linux man page

## Name

**glDeleteTextures** - delete named textures

## C Specification

void **glDeleteTextures** ( GLsizei *n* ,

const GLuint **textures* )

## Parameters

*n*

Specifies the number of textures to be deleted.

*textures*

Specifies an array of textures to be deleted.

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENVZb6pFSt9ZS6CivVjcVa8&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

**glDeleteTextures** deletes *n* textures named by the elements of the array *textures* . After a texture is deleted, it has no contents or dimensionality, and its name is free for reuse (for example by **glGenTextures** ). If a texture that is currently bound is deleted, the binding reverts to 0 (the default texture).

**glDeleteTextures** silently ignores 0's and names that do not correspond to existing textures.

## Notes

**glDeleteTextures** is available only if the GL version is 1.1 or greater.

## Errors

**GL_INVALID_VALUE** is generated if *n* is negative.

**GL_INVALID_OPERATION** is generated if **glDeleteTextures** is executed between the execution of **glBegin** and the corresponding execution of **glEnd** .

## Associated Gets

**glIsTexture**

## See Also

****glAreTexturesResident** (3G)** , ****glBindTexture** (3G)** , ****glCopyTexImage1D** (3G)** , ****glCopyTexImage2D** (3G)** , ****glGenTextures** (3G)** , ****glGet** (3G)** , ****glGetTexParameter** (3G)** , ****glPrioritizeTextures** (3G)** , ****glTexImage1D** (3G)** , ****glTexImage2D** (3G)** , ****glTexParameter** (3G)**