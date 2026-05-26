---
title: "glvertex(3): specify vertex - Linux man pagetemutemu"
source: "https://linux.die.net/man/3/glvertex"
---

# glvertex(3) - Linux man page

## Name

**glVertex2d, glVertex2f, glVertex2i, glVertex2s, glVertex3d, glVertex3f, glVertex3i, glVertex3s, glVertex4d, glVertex4f, glVertex4i, glVertex4s, glVertex2dv, glVertex2fv, glVertex2iv, glVertex2sv, glVertex3dv, glVertex3fv, glVertex3iv, glVertex3sv, glVertex4dv, glVertex4fv, glVertex4iv, glVertex4sv** - specify a vertex

## C Specification

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEHVbCKrGBnIYCSWE35wA8Rg&pixel=true) ![https://img.kwcdn.com/product/temu-avi/image-crop/b505fa92-0ebd-45d5-bba0-c82e21d296e7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/b505fa92-0ebd-45d5-bba0-c82e21d296e7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/c38e20c4-eb8b-4028-a427-e58aa1f233f7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/c38e20c4-eb8b-4028-a427-e58aa1f233f7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

void **glVertex2d** ( GLdouble *x* ,

GLdouble *y* )  
void **glVertex2f** ( GLfloat *x* ,

: GLfloat *y* )

void **glVertex2i** ( GLint *x* ,
: GLint *y* )

void **glVertex2s** ( GLshort *x* ,
: GLshort *y* )

void **glVertex3d** ( GLdouble *x* ,
: 
  GLdouble *y* ,
  
  GLdouble *z* )

void **glVertex3f** ( GLfloat *x* ,
: 
  GLfloat *y* ,
  
  GLfloat *z* )

void **glVertex3i** ( GLint *x* ,
: 
  GLint *y* ,
  
  GLint *z* )

void **glVertex3s** ( GLshort *x* ,
: 
  GLshort *y* ,
  
  GLshort *z* )

void **glVertex4d** ( GLdouble *x* ,
: 
  GLdouble *y* ,
  
  GLdouble *z* ,
  
  GLdouble *w* )

void **glVertex4f** ( GLfloat *x* ,
: 
  GLfloat *y* ,
  
  GLfloat *z* ,
  
  GLfloat *w* )

void **glVertex4i** ( GLint *x* ,
: 
  GLint *y* ,
  
  GLint *z* ,
  
  GLint *w* )

void **glVertex4s** ( GLshort *x* ,
: 
  GLshort *y* ,
  
  GLshort *z* ,
  
  GLshort *w* )

## Parameters

*x* , *y* , *z* , *w*

: Specify *x* , *y* , *z* , and *w* coordinates of a vertex. Not all parameters are present in all forms of the command.

## C Specification

void **glVertex2dv** ( const GLdouble **v* )

void **glVertex2fv** ( const GLfloat **v* )

void **glVertex2iv** ( const GLint **v* )

void **glVertex2sv** ( const GLshort **v* )

void **glVertex3dv** ( const GLdouble **v* )

void **glVertex3fv** ( const GLfloat **v* )

void **glVertex3iv** ( const GLint **v* )

void **glVertex3sv** ( const GLshort **v* )

void **glVertex4dv** ( const GLdouble **v* )

void **glVertex4fv** ( const GLfloat **v* )

void **glVertex4iv** ( const GLint **v* )

void **glVertex4sv** ( const GLshort **v* )

## Parameters

*v*

Specifies a pointer to an array of two, three, or four elements. The elements of a two-element array are *x* and *y* ; of a three-element array, *x* , *y* , and *z* ; and of a four-element array, *x* , *y* , *z* , and *w* .

## Description

**glVertex** commands are used within **glBegin** / **glEnd** pairs to specify point, line, and polygon vertices. The current color, normal, and texture coordinates are associated with the vertex when **glVertex** is called.

When only *x* and *y* are specified, *z* defaults to 0 and *w* defaults to 1. When *x, y,* and *z* are specified, *w* defaults to 1.

## Notes

Invoking **glVertex** outside of a **glBegin** / **glEnd** pair results in undefined behavior.

## See Also

****glBegin** (3G)** , ****glCallList** (3G)** , ****glColor** (3G)** , ****glEdgeFlag** (3G)** , ****glEvalCoord** (3G)** , ****glIndex** (3G)** , ****glMaterial** (3G)** , **  
**glNormal** (3G)** , ****glRect** (3G)** , ****glTexCoord** (3G)** , ****glVertexPointer** (3G)**

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEHVbCKrGBnIYCSWE35wA8Rg&pixel=true) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)