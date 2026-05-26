---
title: "glusphere(3): draw sphere - Linux man pagetemu"
source: "https://linux.die.net/man/3/glusphere"
---

# glusphere(3) - Linux man page

## Name

**gluSphere** - draw a sphere

## C Specification

void **gluSphere** ( GLUquadric* *quad* ,

GLdouble *radius* ,

: 
  GLint *slices* ,
  
  GLint *stacks* )

## Parameters

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEMZZjK9-fikcW5EHWkXPrew&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/ce05a21b5e54419d92b5154c020d5473-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/ce05a21b5e54419d92b5154c020d5473-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

*quad*

Specifies the quadrics object (created with **gluNewQuadric** ).

*radius*

Specifies the radius of the sphere.

*slices*

Specifies the number of subdivisions around the *z* axis (similar to lines of longitude).

*stacks*

Specifies the number of subdivisions along the *z* axis (similar to lines of latitude).

## Description

**gluSphere** draws a sphere of the given radius centered around the origin. The sphere is subdivided around the *z* axis into slices and along the *z* axis into stacks (similar to lines of longitude and latitude).

If the orientation is set to **GLU_OUTSIDE** (with **gluQuadricOrientation** ), then any normals generated point away from the center of the sphere. Otherwise, they point toward the center of the sphere.

If texturing is turned on (with **gluQuadricTexture** ), then texture coordinates are generated so that *t* ranges from 0.0 at $ z ~=~ -^"radius" $ to 1.0 at $ z ~=~ "radius" $ ( *t* increases linearly along longitudinal lines), and *s* ranges from 0.0 at the + *y* axis, to 0.25 at the + *x* axis, to 0.5 at the - *y* axis, to 0.75 at the - *x* axis, and back to 1.0 at the + *y* axis.

## See Also

****gluCylinder** (3G)** , ****gluDisk** (3G)** , ****gluNewQuadric** (3G)** , ****gluPartialDisk** (3G)** , ****gluQuadricOrientation** (3G)** , ****gluQuadricTexture** (3G)**