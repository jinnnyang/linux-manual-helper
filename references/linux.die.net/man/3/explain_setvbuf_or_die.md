---
title: explain_setvbuf_or_die(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/explain_setvbuf_or_die"
---

# explain_setvbuf_or_die(3) - Linux man page

## Name

explain_setvbuf_or_die - stream buffering operations and report errors

## Synopsis

#include <libexplain/setvbuf.h>  
void explain_setvbuf_or_die(FILE *fp, char *data, int mode, size_t size);  
int explain_setvbuf_on_error(FILE *fp, char *data, int mode, size_t size);

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEAe2Um6Gc60IkUXBkKaLfQ&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQnZjLxtm9zqYZkYLuLvB2vm-3JLFeU4hfFCKNJ7y6pR8z0B9VAc_g3QC-frnjHjGm1Wr1IK-fkCyOhs_vxtE0Xl5NhAA)

The **explain_setvbuf_or_die** function is used to call the **[setvbuf](https://linux.die.net/man/3/setvbuf)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_setvbuf](https://linux.die.net/man/3/explain_setvbuf)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_setvbuf_on_error** function is used to call the **[setvbuf](https://linux.die.net/man/3/setvbuf)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_setvbuf](https://linux.die.net/man/3/explain_setvbuf)** (3) function, but still returns to the caller.

*fp*

The fp, exactly as to be passed to the **[setvbuf](https://linux.die.net/man/3/setvbuf)** (3) system call.

*data*

The data, exactly as to be passed to the **[setvbuf](https://linux.die.net/man/3/setvbuf)** (3) system call.

*mode*

The mode, exactly as to be passed to the **[setvbuf](https://linux.die.net/man/3/setvbuf)** (3) system call.

*size*

The size, exactly as to be passed to the **[setvbuf](https://linux.die.net/man/3/setvbuf)** (3) system call.

## Return Value

The **explain_setvbuf_or_die** function only returns on success, see **[setvbuf](https://linux.die.net/man/3/setvbuf)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_setvbuf_on_error** function always returns the value return by the wrapped **[setvbuf](https://linux.die.net/man/3/setvbuf)** (3) system call.

## Example

The **explain_setvbuf_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_setvbuf_or_die(fp, data, mode, size);
  ```

## See Also

**[setvbuf](https://linux.die.net/man/3/setvbuf)** (3)

: stream buffering operations

**[explain_setvbuf](https://linux.die.net/man/3/explain_setvbuf)** (3)
: explain **[setvbuf](https://linux.die.net/man/3/setvbuf)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2010 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)