---
title: gldepthfunc(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/gldepthfunc"
---

# gldepthfunc(3) - Linux man page

## Name

**glDepthFunc** - specify the value used for depth buffer comparisons

## C Specification

void **glDepthFunc** ( GLenum *func* )

## Parameters

*func*

Specifies the depth comparison function. Symbolic constants **GL_NEVER** , **GL_LESS** , **GL_EQUAL** , **GL_LEQUAL** , **GL_GREATER** , **GL_NOTEQUAL** , **GL_GEQUAL** , and **GL_ALWAYS** are accepted. The initial value is **GL_LESS** .

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENVZb6pFSt9ZS6CivVjcVa8&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

**glDepthFunc** specifies the function used to compare each incoming pixel depth value with the depth value present in the depth buffer. The comparison is performed only if depth testing is enabled. (See **glEnable** and **glDisable** of **GL_DEPTH_TEST** .)

*func* specifies the conditions under which the pixel will be drawn. The comparison functions are as follows:

**GL_NEVER**

Never passes.

**GL_LESS**

Passes if the incoming depth value is less than the stored depth value.

**GL_EQUAL**

Passes if the incoming depth value is equal to the stored depth value.

**GL_LEQUAL**

Passes if the incoming depth value is less than or equal to the stored depth value.

**GL_GREATER**

Passes if the incoming depth value is greater than the stored depth value.

**GL_NOTEQUAL**

Passes if the incoming depth value is not equal to the stored depth value.

**GL_GEQUAL**

Passes if the incoming depth value is greater than or equal to the stored depth value.

**GL_ALWAYS**

Always passes.
The initial value of *func* is **GL_LESS** . Initially, depth testing is disabled. Even if the depth buffer exists and the depth mask is non-zero, the depth buffer is not updated if the depth test is disabled.

## Errors

**GL_INVALID_ENUM** is generated if *func* is not an accepted value.

**GL_INVALID_OPERATION** is generated if **glDepthFunc** is executed between the execution of **glBegin** and the corresponding execution of **glEnd** .

## Associated Gets

**glGet** with argument **GL_DEPTH_FUNC  
glIsEnabled** with argument **GL_DEPTH_TEST**

## See Also

****glDepthRange** (3G)** , ****glEnable** (3G)** , ****glPolygonOffset** (3G)**