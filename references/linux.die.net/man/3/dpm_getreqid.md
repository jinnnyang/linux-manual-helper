---
title: "dpm_getreqid(3): request id for set of requests - Linux man pageTemu"
source: "https://linux.die.net/man/3/dpm_getreqid"
---

# dpm_getreqid(3) - Linux man page

## Name

dpm_getreqid - get request id for a set of requests

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "dpm_api.h"**

**int dpm_getreqid (char *** *u_token* **, int *** *nbreplies* **, struct dpm_tokeninfo **** *tokeninfos* **)**

## Description

**dpm_getreqid** gets request id for a set of requests.

The input argument is:

*u_token*
: specifies the user provided description associated with a previous get/put/copy request.

The output arguments are:

*nbreplies*
: will be set to the number of replies in the array of token infos.

*tokeninfos*
: will be set to the address of an array of dpm_tokeninfo structures allocated by the API. The client application is responsible for freeing the array when not needed anymore.

```
struct dpm_tokeninfo {
    char        r_token[CA_MAXDPMTOKENLEN+1];
    time_t    c_time;
};
```

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**EFAULT**
: *nbreplies* or *tokeninfos* is a NULL pointer.

**ENOMEM**
: Memory could not be allocated for storing the reply.

**EINVAL**
: The length of the user request description is greater than 255 or the user request description is unknown.

**SENOSHOST**
: Host unknown.

**SEINTERNAL**
: Database error.

**SECOMERR**
: Communication error.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEjtJt1cXMU_K1pxfyzUq2E&pixel=true) ![img](https://mktimg.kwcdn.com/material-image/69e2422b-391c-4b9c-a936-a799d7839702.png) ">![](https://aimg.kwcdn.com/upload_aimg/material_res/da88290c-664e-470c-be68-ae9ef78ec406.png.slim.png) ![img](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR6D8W9_NBPA2-oLPMedLUsQdnhEEy4UsgKRFkH8a6duaR6PedLSfYFN7AJKhYxqxcBxHLw7nWE9pFzQ019U0Z_h97Ahg)