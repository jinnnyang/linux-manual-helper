---
title: "dpm_relfiles(3): release set of files - Linux man page"
source: "https://linux.die.net/man/3/dpm_relfiles"
---

# dpm_relfiles(3) - Linux man page

## Name

dpm_relfiles - release a set of files

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "dpm_api.h"**

**int dpm_relfiles (char *** *r_token* **, int** *nbsurls* **, char **** *surls* **, int** *keepspace* **, int *** *nbreplies* **, struct dpm_filestatus **** *filestatuses* **)**

## Description

**dpm_relfiles** releases a set of files.

The input arguments are:

*r_token*
: specifies the token returned by a previous get/put/copy request.

*nbsurls*
: specifies the number of files belonging to the request.

*surls*
: specifies the array of file names.

*keepspace*
: This field is currently ignored.

The output arguments are:

*nbreplies*
: will be set to the number of replies in the array of file statuses.

*filestatuses*
: will be set to the address of an array of dpm_filestatus structures allocated by the API. The client application is responsible for freeing the array when not needed anymore.

```
struct dpm_filestatus {
    char        *surl;
    int        status;
    char        *errstring;
};
```

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**EFAULT**
: *r_token* , *surls* , *nbreplies* or *filestatuses* is a NULL pointer.

**ENOMEM**
: Memory could not be allocated for marshalling the request.

**EINVAL**
: *nbsurls* is not strictly positive, the token is not known or all file requests have errors.

**SENOSHOST**
: Host unknown.

**SEINTERNAL**
: Database error.

**SECOMERR**
: Communication error.