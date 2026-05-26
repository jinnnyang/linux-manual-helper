---
title: gluunproject(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/gluunproject"
---

# gluunproject(3) - Linux man page

## Name

**gluUnProject** - map window coordinates to object coordinates

## C Specification

GLint **gluUnProject** ( GLdouble *winX* ,

GLdouble *winY* ,

: 
  GLdouble *winZ* ,
  
  const GLdouble **model* ,
  
  const GLdouble **proj* ,
  
  const GLint **view* ,
  
  GLdouble* *objX* ,
  
  GLdouble* *objY* ,
  
  GLdouble* *objZ* )

## Parameters

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEHVbCKrGBnIYCSWE35wA8Rg&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

*winX* , *winY* , *winZ*

Specify the window coordinates to be mapped.

*model*

Specifies the modelview matrix (as from a **glGetDoublev** call).

*proj*

Specifies the projection matrix (as from a **glGetDoublev** call).

*view*

Specifies the viewport (as from a **glGetIntegerv** call).
*objX* , *objY* , *objZ*

Returns the computed object coordinates.

## Description

**gluUnProject** maps the specified window coordinates into object coordinates using *model* , *proj* , and *view* . The result is stored in *objX* , *objY* , and *objZ* . A return value of **GL_TRUE** indicates success; a return value of **GL_FALSE** indicates failure.

To compute the coordinates ( *objX* , *objY* , and *objZ* ), **gluUnProject** multiplies the normalized device coordinates by the inverse of *model* * *proj* as follows:

$INV()$ denotes matrix inversion. W is an unused variable, included for consistent matrix notation.

## See Also

****glGet** (3G)** , ****gluProject** (3G)**