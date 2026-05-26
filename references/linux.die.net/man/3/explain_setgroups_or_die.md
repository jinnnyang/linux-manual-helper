---
title: explain_setgroups_or_die(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/explain_setgroups_or_die"
---

# explain_setgroups_or_die(3) - Linux man page

## Name

explain_setgroups_or_die - set supplementary group IDs and report errors

## Synopsis

#include <libexplain/setgroups.h>  
void explain_setgroups_or_die(size_t data_size, const gid_t *data);  
int explain_setgroups_on_error(size_t data_size, const gid_t *data);

## Description

The **explain_setgroups_or_die** function is used to call the **[setgroups](https://linux.die.net/man/2/setgroups)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_setgroups](https://linux.die.net/man/3/explain_setgroups)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_setgroups_on_error** function is used to call the **[setgroups](https://linux.die.net/man/2/setgroups)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_setgroups](https://linux.die.net/man/3/explain_setgroups)** (3) function, but still returns to the caller.

*data_size*
: The data_size, exactly as to be passed to the **[setgroups](https://linux.die.net/man/2/setgroups)** (2) system call.

*data*

The data, exactly as to be passed to the **[setgroups](https://linux.die.net/man/2/setgroups)** (2) system call.

## Return Value

The **explain_setgroups_or_die** function only returns on success, see **[setgroups](https://linux.die.net/man/2/setgroups)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_setgroups_on_error** function always returns the value return by the wrapped **[setgroups](https://linux.die.net/man/2/setgroups)** (2) system call.

## Example

The **explain_setgroups_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_setgroups_or_die(data_size, data);
  ```

## See Also

**[setgroups](https://linux.die.net/man/2/setgroups)** (2)

: get/set list of supplementary group IDs

**[explain_setgroups](https://linux.die.net/man/3/explain_setgroups)** (3)
: explain **[setgroups](https://linux.die.net/man/2/setgroups)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDxW7ta0bPRsB4QK8n2Al9M&pixel=true) ![img](https://mktimg.kwcdn.com/material-image/69e2422b-391c-4b9c-a936-a799d7839702.png) ">![](https://aimg.kwcdn.com/upload_aimg/material_res/da88290c-664e-470c-be68-ae9ef78ec406.png.slim.png) ![img](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRtPNXzd_oKqnq9Qdy2ToqcNkV6oVtuyOBZvV9c2KFzhlPnIW9Y4HaWBvQA4k9woQDdourVa_Y1pl0W0s9KuvVoCrLZGQ)