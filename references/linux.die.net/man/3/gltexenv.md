---
title: "gltexenv(3): set texture environment parameters - Linux man page"
source: "https://linux.die.net/man/3/gltexenv"
---

# gltexenv(3) - Linux man page

## Name

**glTexEnvf, glTexEnvi, glTexEnvfv, glTexEnviv** - set texture environment parameters

## C Specification

void **glTexEnvf** ( GLenum *target* ,

GLenum *pname* ,

: GLfloat *param* )

void **glTexEnvi** ( GLenum *target* ,
: 
  GLenum *pname* ,
  
  GLint *param* )

## Parameters

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&

*target*

Specifies a texture environment. Must be **GL_TEXTURE_ENV** .

*pname*

Specifies the symbolic name of a single-valued texture environment parameter. Must be **GL_TEXTURE_ENV_MODE** .

*param*

Specifies a single symbolic constant, one of **GL_MODULATE** , **GL_DECAL** , **GL_BLEND** , or **GL_REPLACE** .

## C Specification

void **glTexEnvfv** ( GLenum *target* ,

GLenum *pname* ,

: const GLfloat **params* )

void **glTexEnviv** ( GLenum *target* ,
: 
  GLenum *pname* ,
  
  const GLint **params* )

## Parameters

*target*

Specifies a texture environment. Must be
**GL_TEXTURE_ENV** .
*pname*

Specifies the symbolic name of a texture environment parameter. Accepted values are **GL_TEXTURE_ENV_MODE** and **GL_TEXTURE_ENV_COLOR** .

*params*

Specifies a pointer to a parameter array that contains either a single symbolic constant or an RGBA color.

## Description

A texture environment specifies how texture values are interpreted when a fragment is textured. *target* must be **GL_TEXTURE_ENV** . *pname* can be either **GL_TEXTURE_ENV_MODE** or **GL_TEXTURE_ENV_COLOR** .

If *pname* is **GL_TEXTURE_ENV_MODE** , then *params* is (or points to) the symbolic name of a texture function. Four texture functions may be specified: **GL_MODULATE** , **GL_DECAL** , **GL_BLEND** , and **GL_REPLACE** .

A texture function acts on the fragment to be textured using the texture image value that applies to the fragment (see **glTexParameter** ) and produces an RGBA color for that fragment. The following table shows how the RGBA color is produced for each of the three texture functions that can be chosen. $C$ is a triple of color values (RGB) and $A$ is the associated alpha value. RGBA values extracted from a texture image are in the range [0,1]. The subscript $f$ refers to the incoming fragment, the subscript $t$ to the texture image, the subscript $c$ to the texture environment color, and subscript $v$ indicates a value produced by the texture function.

A texture image can have up to four components per texture element (see **glTexImage1D** , **glTexImage2D** , **glTexImage3D** , **glCopyTexImage1D** , and **glCopyTexImage2D** ). In a one-component image, $L sub t$ indicates that single component. A two-component image uses $L sub t$ and $A sub t$. A three-component image has only a color value, $C sub t$. A four-component image has both a color value $C sub t$ and an alpha value $A sub t$.

**If** *pname* **is GL_TEXTURE_ENV_COLOR,** *params* **is a pointer to an array that holds an RGBA color consisting of four values. Integer color components are interpreted linearly such that the most positive integer maps to 1.0, and the most negative integer maps to -1.0. The values are clamped to the range [0,1] when they are specified. $C sub c$ takes these four values.**

**GL_TEXTURE_ENV_MODE** defaults to **GL_MODULATE** and **GL_TEXTURE_ENV_COLOR** defaults to (0, 0, 0, 0).

## Notes

**GL_REPLACE** may only be used if the GL version is 1.1 or greater.

Internal formats other than 1, 2, 3, or 4 may only be used if the GL version is 1.1 or greater.

When the **GL_ARB_multitexture** extension is supported, **glTexEnv** controls the texture environment for the current active texture unit, selected by **glActiveTextureARB** . **GL_INVALID_ENUM** is generated when *target* or *pname* is not one of the accepted defined values, or when *params* should have a defined constant value (based on the value of *pname* ) and does not.

**GL_INVALID_OPERATION** is generated if **glTexEnv** is executed between the execution of **glBegin** and the corresponding execution of **glEnd** .

## Associated Gets

**glGetTexEnv**

## See Also

****glActiveTextureARB** (3G)** , ****glCopyPixels** (3G)** , ****glCopyTexImage1D** (3G)** , ****glCopyTexImage2D** (3G)** , ****glCopyTexSubImage1D** (3G)** , ****glCopyTexSubImage2D** (3G)** , ****glCopyTexSubImage3D** (3G)** , ****glTexImage1D** (3G)** , ****glTexImage2D** (3G)** , ****glTexImage3D** (3G)** , ****glTexParameter** (3G)** , ****glTexSubImage1D** (3G)** , ****glTexSubImage2D** (3G)** , ****glTexSubImage3D** (3G)**