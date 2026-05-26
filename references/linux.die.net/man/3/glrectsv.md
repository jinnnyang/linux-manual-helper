---
title: "glrectsv(3): draw rectangle - Linux man pagetemu"
source: "https://linux.die.net/man/3/glrectsv"
---

# glrectsv(3) - Linux man page

## Name

**glRectd, glRectf, glRecti, glRects, glRectdv, glRectfv, glRectiv, glRectsv** - draw a rectangle

## C Specification

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENOUrAg3yzfMtEiGytErtUk&pixel=true) ![https://img.kwcdn.com/product/fancy/0801fb79-b14c-493d-af8e-fb59fde4a239.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/0801fb79-b14c-493d-af8e-fb59fde4a239.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

void **glRectd** ( GLdouble *x1* ,

GLdouble *y1* ,

: 
  GLdouble *x2* ,
  
  GLdouble *y2* )

void **glRectf** ( GLfloat *x1* ,
: 
  GLfloat *y1* ,
  
  GLfloat *x2* ,
  
  GLfloat *y2* )

void **glRecti** ( GLint *x1* ,
: 
  GLint *y1* ,
  
  GLint *x2* ,
  
  GLint *y2* )

void **glRects** ( GLshort *x1* ,
: 
  GLshort *y1* ,
  
  GLshort *x2* ,
  
  GLshort *y2* )

## Parameters

*x1* , *y1*

Specify one vertex of a rectangle.

*x2* , *y2*

Specify the opposite vertex of the rectangle.

## C Specification

void **glRectdv** ( const GLdouble **v1* ,

const GLdouble **v2* )  
void **glRectfv** ( const GLfloat **v1* ,

: const GLfloat **v2* )

void **glRectiv** ( const GLint **v1* ,
: const GLint **v2* )

void **glRectsv** ( const GLshort **v1* ,
: const GLshort **v2* )

## Parameters

*v1*

Specifies a pointer to one vertex of a rectangle.

*v2*

Specifies a pointer to the opposite vertex of the rectangle.

## Description

**glRect** supports efficient specification of rectangles as two corner points. Each rectangle command takes four arguments, organized either as two consecutive pairs of ( *x* , *y* ) coordinates, or as two pointers to arrays, each containing an ( *x* , *y* ) pair. The resulting rectangle is defined in the *z* = 0 plane.

**glRect** ( *x1* , *y1* , *x2* , *y2* ) is exactly equivalent to the following sequence: glBegin( **GL_POLYGON** ); glVertex2( *x1* , *y1* ); glVertex2( *x2* , *y1* ); glVertex2( *x2* , *y2* ); glVertex2( *x1* , *y2* ); glEnd(); Note that if the second vertex is above and to the right of the first vertex, the rectangle is constructed with a counterclockwise winding.

## Errors

**GL_INVALID_OPERATION** is generated if **glRect** is executed between the execution of **glBegin** and the corresponding execution of **glEnd** .

## See Also

****glBegin** (3G)** , ****glVertex** (3G)**