---
title: gluunproject4(3) - Linux man pagetemutemu
source: "https://linux.die.net/man/3/gluunproject4"
---

# gluunproject4(3) - Linux man page

## Name

**gluUnProject4** - map window and clip coordinates to object coordinates

## C Specification

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEHVbCKrGBnIYCSWE35wA8Rg&pixel=true) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/thumbnail/s/c0d4c6286a90437e201a09a21207eaee_d970348955a7.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/thumbnail/s/c0d4c6286a90437e201a09a21207eaee_d970348955a7.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

GLint **gluUnProject4** ( GLdouble *winX* ,

GLdouble *winY* ,

GLdouble *winZ* ,

GLdouble *clipW* ,

const GLdouble **model* ,

const GLdouble **proj* ,

const GLint **view* ,

GLdouble *near* ,

GLdouble *far* ,

GLdouble* *objX* ,

GLdouble* *objY* ,

GLdouble* *objZ* ,

GLdouble* *objW* )

## Parameters

*winX* , *winY* , *winZ*

Specify the window coordinates to be mapped.

*clipW*

Specify the clip w coordinate to be mapped.

*model*

Specifies the modelview matrix (as from a **glGetDoublev** call).

*proj*

Specifies the projection matrix (as from a **glGetDoublev** call).

*view*

Specifies the viewport (as from a **glGetIntegerv** call).

*near* , *far*

Specifies the near and far planes (as from a **glGetDoublev** call).
*objX* , *objY* , *objZ* , *objW*

Returns the computed object coordinates.

## Description

**gluUnProject4** maps the specified window coordinates *winX* , *winY* and *winZ* and its clip w coordinate *clipW* into object coordinates ( *objX* , *objY* , *objZ* , *objW* ) using *model* , *proj* and *view* . *clipW* can be other than 1 as for vertices in **glFeedbackBuffer** when data type **GL_4D_COLOR_TEXTURE** is returned. This also handles the case where the *near* and *far* planes are different from the default, 0 and 1, respectively. A return value of **GL_TRUE** indicates success; a return value of **GL_FALSE** indicates failure.

To compute the coordinates ( *objX* , *objY* , *objZ* and *objW* ), **gluUnProject4** multiplies the normalized device coordinates by the inverse of *model* * *proj* as follows:

$INV()$ denotes matrix inversion.

**gluUnProject4** is equivalent to **gluUnProject** when *clipW* is 1, *near* is 0 and *far* is 1.

## Notes

**gluUnProject4** is available only if the GLU version is 1.3 or greater.

## See Also

****glGet** (3G)** , ****glFeedbackBuffer** (3G)** , ****gluProject** (3G)** , ****gluUnProject** (3G)**

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEHVbCKrGBnIYCSWE35wA8Rg&pixel=true) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)