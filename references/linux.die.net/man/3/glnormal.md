---
title: "glnormal(3): set current normal vector - Linux man pageTemu"
source: "https://linux.die.net/man/3/glnormal"
---

# glnormal(3) - Linux man page

## Name

**glNormal3b, glNormal3d, glNormal3f, glNormal3i, glNormal3s, glNormal3bv, glNormal3dv, glNormal3fv, glNormal3iv, glNormal3sv** - set the current normal vector

## C Specification

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEOgYdoZ5G5UWAG1MweXxtiQ&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png) -31%  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png) -34%  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png)

void **glNormal3b** ( GLbyte *nx* ,

GLbyte *ny* ,

: GLbyte *nz* )

void **glNormal3d** ( GLdouble *nx* ,
: 
  GLdouble *ny* ,
  
  GLdouble *nz* )

void **glNormal3f** ( GLfloat *nx* ,
: 
  GLfloat *ny* ,
  
  GLfloat *nz* )

void **glNormal3i** ( GLint *nx* ,
: 
  GLint *ny* ,
  
  GLint *nz* )

void **glNormal3s** ( GLshort *nx* ,
: 
  GLshort *ny* ,
  
  GLshort *nz* )

## Parameters

*nx* , *ny* , *nz*

: Specify the $x$, $y$, and $z$ coordinates of the new current normal. The initial value of the current normal is the unit vector, (0, 0, 1).

## C Specification

void **glNormal3bv** ( const GLbyte **v* )

void **glNormal3dv** ( const GLdouble **v* )

void **glNormal3fv** ( const GLfloat **v* )

void **glNormal3iv** ( const GLint **v* )

void **glNormal3sv** ( const GLshort **v* )

## Parameters

*v*

Specifies a pointer to an array of three elements: the $x$, $y$, and $z$ coordinates of the new current normal.

## Description

The current normal is set to the given coordinates whenever **glNormal** is issued. Byte, short, or integer arguments are converted to floating-point with a linear mapping that maps the most positive representable integer value to 1.0, and the most negative representable integer value to -1.0.

Normals specified with **glNormal** need not have unit length. If **GL_NORMALIZE** is enabled, then normals of any length specified with **glNormal** are normalized after transformation. If **GL_RESCALE_NORMAL** is enabled, normals are scaled by a scaling factor derived from the modelview matrix. **GL_RESCALE_NORMAL** requires that the originally specified normals were of unit length, and that the modelview matrix contain only uniform scales for proper results. To enable and disable normalization, call **glEnable** and **glDisable** with either **GL_NORMALIZE** or **GL_RESCALE_NORMAL** . Normalization is initially disabled.

## Notes

The current normal can be updated at any time. In particular, **glNormal** can be called between a call to **glBegin** and the corresponding call to **glEnd** .

## Associated Gets

**glGet** with argument **GL_CURRENT_NORMAL  
glIsEnabled** with argument **GL_NORMALIZE  
glIsEnabled** with argument **GL_RESCALE_NORMAL**

## See Also

****glBegin** (3G)** , ****glColor** (3G)** , ****glIndex** (3G)** , ****glNormalPointer** (3G)** , ****glTexCoord** (3G)** , ****glVertex** (3G)**