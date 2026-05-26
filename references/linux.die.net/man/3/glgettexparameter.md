---
title: glgettexparameter(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/glgettexparameter"
---

# glgettexparameter(3) - Linux man page

## Name

**glGetTexParameterfv, glGetTexParameteriv** - return texture parameter values

## C Specification

void **glGetTexParameterfv** ( GLenum *target* ,

GLenum *pname* ,

GLfloat **params* )

void **glGetTexParameteriv** ( GLenum *target* ,

GLenum *pname* ,

GLint **params* )

## Parameters

*target*

Specifies the symbolic name of the target texture. **GL_TEXTURE_1D** , **GL_TEXTURE_2D** , and **GL_TEXTURE_3D** are accepted.

*pname*

Specifies the symbolic name of a texture parameter. **GL_TEXTURE_MAG_FILTER** , **GL_TEXTURE_MIN_FILTER** , **GL_TEXTURE_MIN_LOD** , **GL_TEXTURE_MAX_LOD** , **GL_TEXTURE_BASE_LEVEL** , **GL_TEXTURE_MAX_LEVEL** , **GL_TEXTURE_WRAP_S** , **GL_TEXTURE_WRAP_T** , **GL_TEXTURE_WRAP_R** , **GL_TEXTURE_BORDER_COLOR** , **GL_TEXTURE_PRIORITY** , and **GL_TEXTURE_RESIDENT** are accepted.

*params*

Returns the texture parameters.

## Description

**glGetTexParameter** returns in *params* the value or values of the texture parameter specified as *pname* . *target* defines the target texture, either **GL_TEXTURE_1D** , **GL_TEXTURE_2D** , or **GL_TEXTURE_3D** to specify one-, two-, or three-dimensional texturing. *pname* accepts the same symbols as **glTexParameter** , with the same interpretations:

**GL_TEXTURE_MAG_FILTER**

Returns the single-valued texture magnification filter, a symbolic constant. The initial value is **GL_LINEAR** .

**GL_TEXTURE_MIN_FILTER**

Returns the single-valued texture minification filter, a symbolic constant. The initial value is **GL_NEAREST_MIPMAP_LINEAR** .

**GL_TEXTURE_MIN_LOD**

Returns the single-valued texture minimum level-of-detail value. The initial value is $-1000$.

**GL_TEXTURE_MAX_LOD**

Returns the single-valued texture maximum level-of-detail value. The initial value is 1000.

**GL_TEXTURE_BASE_LEVEL**

Returns the single-valued base texture mipmap level. The initial value is 0.

**GL_TEXTURE_MAX_LEVEL**

Returns the single-valued maximum texture mipmap array level. The initial value is 1000.

**GL_TEXTURE_WRAP_S**

Returns the single-valued wrapping function for texture coordinate $s$, a symbolic constant. The initial value is **GL_REPEAT** .

**GL_TEXTURE_WRAP_T**

Returns the single-valued wrapping function for texture coordinate $t$, a symbolic constant. The initial value is **GL_REPEAT** .

**GL_TEXTURE_WRAP_R**

Returns the single-valued wrapping function for texture coordinate $r$, a symbolic constant. The initial value is **GL_REPEAT** .

**GL_TEXTURE_BORDER_COLOR**

Returns four integer or floating-point numbers that comprise the RGBA color of the texture border. Floating-point values are returned in the range [0, 1]. Integer values are returned as a linear mapping of the internal floating-point representation such that 1.0 maps to the most positive representable integer and -1.0 maps to the most negative representable integer. The initial value is (0, 0, 0, 0).

**GL_TEXTURE_PRIORITY**

Returns the residence priority of the target texture (or the named texture bound to it). The initial value is 1. See **glPrioritizeTextures** .

**GL_TEXTURE_RESIDENT**

Returns the residence status of the target texture. If the value returned in *params* is **GL_TRUE** , the texture is resident in texture memory. See **glAreTexturesResident** .

## Notes

**GL_TEXTURE_PRIORITY** and **GL_TEXTURE_RESIDENT** are available only if the GL version is 1.1 or greater.

**GL_TEXTURE_3D** , **GL_TEXTURE_MIN_LOD** , **GL_TEXTURE_MAX_LOD** , **GL_TEXTURE_BASE_LEVEL** , **GL_TEXTURE_MAX_LEVEL** , and **GL_TEXTURE_WRAP_R** are available only if the GL version is 1.2 or greater.

If an error is generated, no change is made to the contents of *params* .

## Errors

**GL_INVALID_ENUM** is generated if *target* or *pname* is not an accepted value.

**GL_INVALID_OPERATION** is generated if **glGetTexParameter** is executed between the execution of **glBegin** and the corresponding execution of **glEnd** .

## See Also

****glAreTexturesResident** (3G)** , ****glPrioritizeTextures** (3G)** , ****glTexParameter** (3G)**

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJK9YHqejvWyu4qioUE_edg&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)