---
title: "glcolor3ubv(3): set current color - Linux man pagetemu"
source: "https://linux.die.net/man/3/glcolor3ubv"
---

# glcolor3ubv(3) - Linux man page

## Name

**glColor3b, glColor3d, glColor3f, glColor3i, glColor3s, glColor3ub, glColor3ui, glColor3us, glColor4b, glColor4d, glColor4f, glColor4i, glColor4s, glColor4ub, glColor4ui, glColor4us, glColor3bv, glColor3dv, glColor3fv, glColor3iv, glColor3sv, glColor3ubv, glColor3uiv, glColor3usv, glColor4bv, glColor4dv, glColor4fv, glColor4iv, glColor4sv, glColor4ubv, glColor4uiv, glColor4usv** - set the current color

## C Specification

void **glColor3b** ( GLbyte *red* ,

GLbyte *green* ,

: GLbyte *blue* )

void **glColor3d** ( GLdouble *red* ,
: 
  GLdouble *green* ,
  
  GLdouble *blue* )

void **glColor3f** ( GLfloat *red* ,
: 
  GLfloat *green* ,
  
  GLfloat *blue* )

void **glColor3i** ( GLint *red* ,
: 
  GLint *green* ,
  
  GLint *blue* )

void **glColor3s** ( GLshort *red* ,
: 
  GLshort *green* ,
  
  GLshort *blue* )

void **glColor3ub** ( GLubyte *red* ,

GLubyte *green* ,

: GLubyte *blue* )

void **glColor3ui** ( GLuint *red* ,
: 
  GLuint *green* ,
  
  GLuint *blue* )

void **glColor3us** ( GLushort *red* ,
: 
  GLushort *green* ,
  
  GLushort *blue* )

void **glColor4b** ( GLbyte *red* ,

GLbyte *green* ,

: 
  GLbyte *blue* ,
  
  GLbyte *alpha* )

void **glColor4d** ( GLdouble *red* ,
: 
  GLdouble *green* ,
  
  GLdouble *blue* ,
  
  GLdouble *alpha* )

void **glColor4f** ( GLfloat *red* ,
: 
  GLfloat *green* ,
  
  GLfloat *blue* ,
  
  GLfloat *alpha* )

void **glColor4i** ( GLint *red* ,
: 
  GLint *green* ,
  
  GLint *blue* ,
  
  GLint *alpha* )

void **glColor4s** ( GLshort *red* ,
: 
  GLshort *green* ,
  
  GLshort *blue* ,
  
  GLshort *alpha* )

void **glColor4ub** ( GLubyte *red* ,

GLubyte *green* ,

: 
  GLubyte *blue* ,
  
  GLubyte *alpha* )

void **glColor4ui** ( GLuint *red* ,
: 
  GLuint *green* ,
  
  GLuint *blue* ,
  
  GLuint *alpha* )

void **glColor4us** ( GLushort *red* ,
: 
  GLushort *green* ,
  
  GLushort *blue* ,
  
  GLushort *alpha* )

## Parameters

*red* , *green* , *blue*

Specify new red, green, and blue values for the current color.

*alpha*

Specifies a new alpha value for the current color. Included only in the four-argument **glColor4** commands.

## C Specification

void **glColor3bv** ( const GLbyte **v* )

void **glColor3dv** ( const GLdouble **v* )

void **glColor3fv** ( const GLfloat **v* )

void **glColor3iv** ( const GLint **v* )

void **glColor3sv** ( const GLshort **v* )

void **glColor3ubv** ( const GLubyte **v* )

void **glColor3uiv** ( const GLuint **v* )

void **glColor3usv** ( const GLushort **v* )

void **glColor4bv** ( const GLbyte **v* )

void **glColor4dv** ( const GLdouble **v* )

void **glColor4fv** ( const GLfloat **v* )

void **glColor4iv** ( const GLint **v* )

void **glColor4sv** ( const GLshort **v* )

void **glColor4ubv** ( const GLubyte **v* )

void **glColor4uiv** ( const GLuint **v* )

void **glColor4usv** ( const GLushort **v* )

## Parameters

*v*

Specifies a pointer to an array that contains red, green, blue, and (sometimes) alpha values.

## Description

The GL stores both a current single-valued color index and a current four-valued RGBA color. **glColor** sets a new four-valued RGBA color. **glColor** has two major variants: **glColor3** and **glColor4** . **glColor3** variants specify new red, green, and blue values explicitly and set the current alpha value to 1.0 (full intensity) implicitly. **glColor4** variants specify all four color components explicitly.

**glColor3b** , **glColor4b** , **glColor3s** , **glColor4s** , **glColor3i** , and **glColor4i** take three or four signed byte, short, or long integers as arguments. When **v** is appended to the name, the color commands can take a pointer to an array of such values.

Current color values are stored in floating-point , with unspecified mantissa and exponent sizes. Unsigned integer color components, when specified, are linearly mapped to floating-point values such that the largest representable value maps to 1.0 (full intensity), and 0 maps to 0.0 (zero intensity). Signed integer color components, when specified, are linearly mapped to floating-point values such that the most positive representable value maps to 1.0, and the most negative representable value maps to -1.0. (Note that this mapping does not convert 0 precisely to 0.0.) Floating-point values are mapped directly.

Neither floating-point nor signed integer values are clamped to the range [0,1] before the current color is updated. However, color components are clamped to this range before they are interpolated or written into a color buffer.

## Notes

The initial value for the current color is (1, 1, 1, 1).

The current color can be updated at any time. In particular, **glColor** can be called between a call to **glBegin** and the corresponding call to **glEnd** .

## Associated Gets

**glGet** with argument **GL_CURRENT_COLOR  
glGet** with argument **GL_RGBA_MODE**

## See Also

****glIndex** (3G)**

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEOG4lwDTgvkwinKiay7oMF0&pixel=true) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRclJ9rCtWFKMeq6swbOF1zAesHwc6xcSVvQQ3G_huUU8To6ZC0-VjetHA3KTM-fivRTKWcHG5yi2qeeMrDN3nebtcE4Q)