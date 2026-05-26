---
title: dpm_getreqsummary(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/dpm_getreqsummary"
---

# dpm_getreqsummary(3) - Linux man page

## Name

dpm_getreqsummary - get summary for a set of requests

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "dpm_api.h"**

**int dpm_getreqsummary (int** *nbtokens* **, char **** *r_tokens* **, int *** *nbreplies* **, struct dpm_reqsummary **** *summaries* **)**

## Description

**dpm_getreqsummary** gets summary for a set of requests.

The input arguments are:

*nbtokens*
: specifies the number of tokens in the request.

*r_tokens*
: specifies an array of tokens returned by previous get/put/copy requests.

The output arguments are:

*nbreplies*
: will be set to the number of replies in the array of request summaries.

*summaries*
: will be set to the address of an array of dpm_reqsummary structures allocated by the API. The client application is responsible for freeing the array when not needed anymore.

```
struct dpm_reqsummary {
    char        r_token[CA_MAXDPMTOKENLEN+1];
    char        r_type;
    int        nb_reqfiles;
    int        nb_queued;
    int        nb_finished;
    int        nb_progress;
};
```

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**EFAULT**
: *r_tokens* , *nbreplies* or *summaries* is a NULL pointer.

**ENOMEM**
: Memory could not be allocated for storing the reply.

**EINVAL**
: *nbtokens* is not strictly positive or the specified tokens are invalid/unknown.

**SENOSHOST**
: Host unknown.

**SEINTERNAL**
: Database error.

**SECOMERR**
: Communication error.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEjtJt1cXMU_K1pxfyzUq2E&pixel=true) ![img](https://mktimg.kwcdn.com/material-image/69e2422b-391c-4b9c-a936-a799d7839702.png) ">![](https://aimg.kwcdn.com/upload_aimg/material_res/da88290c-664e-470c-be68-ae9ef78ec406.png.slim.png) ![img](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQyDoaXsTRIvonL4vk6sISc2VQSJHFopA411rH0xW9tMXyb-1bQiCKWYVNQqHUvS-0AdqI425k2gaz3iWpj6sJ7DESyvQ)