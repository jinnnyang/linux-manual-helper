---
title: "fgetpos(3): reposition stream - Linux man pageTemu"
source: "https://linux.die.net/man/3/fgetpos"
---

# fgetpos(3) - Linux man page

## Name

fgetpos, fseek, fsetpos, ftell, rewind - reposition a stream

## Synopsis

rwvf+!3=716624%9aihwc)!72029072'9efotm(&2006545?&>`dopb/%92&7&ptpf/%72bgipf+!3=215106%9aihwc)!725201`dopb/%Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELPN15VVMhla8b8bSNKjvl8&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png) -31%  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png) -34%  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSyJ1mLxDvzHTdbbPxTFspQf7dOAoza4hcd5ZQwh3rZaxhiPv-K26UxlASRRg2ItYXbfq8fBQO6lWjAWPvKaDgx2kg-0g) **#include <[stdio.h](https://linux.die.net/include/stdio.h)>**

**int fseek(FILE *** *stream* **, long** *offset* **, int** *whence* **);**

**long ftell(FILE *** *stream* **);**

**void rewind(FILE *** *stream* **);**

**int fgetpos(FILE *** *stream* **, fpos_t *** *pos* **);**  
**int fsetpos(FILE *** *stream* **, fpos_t *** *pos* **);**

## Description

The **fseek** () function sets the file position indicator for the stream pointed to by *stream* . The new position, measured in bytes, is obtained by adding *offset* bytes to the position specified by *whence* . If *whence* is set to **SEEK_SET** , **SEEK_CUR** , or **SEEK_END** , the offset is relative to the start of the file, the current position indicator, or end-of-file, respectively. A successful call to the **fseek** () function clears the end-of-file indicator for the stream and undoes any effects of the ***[ungetc](https://linux.die.net/man/3/ungetc)** (3)* function on the same stream.

The **ftell** () function obtains the current value of the file position indicator for the stream pointed to by *stream* .

The **rewind** () function sets the file position indicator for the stream pointed to by *stream* to the beginning of the file. It is equivalent to:

> (void) fseek(stream, 0L, SEEK_SET)

except that the error indicator for the stream is also cleared (see ***[clearerr](https://linux.die.net/man/3/clearerr)** (3)* ).

The **fgetpos** () and **fsetpos** () functions are alternate interfaces equivalent to **ftell** () and **fseek** () (with *whence* set to **SEEK_SET** ), setting and storing the current value of the file offset into or from the object referenced by *pos* . On some non-UNIX systems, an *fpos_t* object may be a complex object and these routines may be the only way to portably reposition a text stream.

## Return Value

The **rewind** () function returns no value. Upon successful completion, **fgetpos** (), **fseek** (), **fsetpos** () return 0, and **ftell** () returns the current offset. Otherwise, -1 is returned and *errno* is set to indicate the error.

## Errors

**EBADF**
: The *stream* specified is not a seekable stream.

**EINVAL**
: The *whence* argument to **fseek** () was not **SEEK_SET** , **SEEK_END** , or **SEEK_CUR** .

The functions **fgetpos** (), **fseek** (), **fsetpos** (), and **ftell** () may also fail and set *errno* for any of the errors specified for the routines ***[fflush](https://linux.die.net/man/3/fflush)** (3)* , ***[fstat](https://linux.die.net/man/2/fstat)** (2)* , ***[lseek](https://linux.die.net/man/2/lseek)** (2)* , and ***[malloc](https://linux.die.net/man/3/malloc)** (3)* .

## Conforming to

C89, C99.

## See Also

***[lseek](https://linux.die.net/man/2/lseek)** (2)* , ***[fseeko](https://linux.die.net/man/3/fseeko)** (3)*

## Referenced By

**[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_fgetpos](https://linux.die.net/man/3/explain_fgetpos)** (3), **[explain_fgetpos_or_die](https://linux.die.net/man/3/explain_fgetpos_or_die)** (3), **[fopen](https://linux.die.net/man/3/fopen)** (3)