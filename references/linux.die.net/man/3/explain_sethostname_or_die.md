---
title: explain_sethostname_or_die(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/explain_sethostname_or_die"
---

# explain_sethostname_or_die(3) - Linux man page

## Name

explain_sethostname_or_die - get/set hostname and report errors

## Synopsis

#include <libexplain/sethostname.h>  
void explain_sethostname_or_die(const char *name, size_t name_size);  
intexplain_sethostname_on_error(const char *name, size_t name_size);

## Description

The **explain_sethostname_or_die** function is used to call the **[sethostname](https://linux.die.net/man/2/sethostname)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_sethostname](https://linux.die.net/man/3/explain_sethostname)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_sethostname_on_error** function is used to call the **[sethostname](https://linux.die.net/man/2/sethostname)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_sethostname](https://linux.die.net/man/3/explain_sethostname)** (3) function, but still returns to the caller.

*name*

The name, exactly as to be passed to the **[sethostname](https://linux.die.net/man/2/sethostname)** (2) system call.
*name_size*
: The name_size, exactly as to be passed to the **[sethostname](https://linux.die.net/man/2/sethostname)** (2) system call.

## Return Value

The **explain_sethostname_or_die** function only returns on success, see **[sethostname](https://linux.die.net/man/2/sethostname)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_sethostname_on_error** function always returns the value return by the wrapped **[sethostname](https://linux.die.net/man/2/sethostname)** (2) system call.

## Example

The **explain_sethostname_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_sethostname_or_die(name, name_size);
  ```

## See Also

**[sethostname](https://linux.die.net/man/2/sethostname)** (2)

: get/set hostname

**[explain_sethostname](https://linux.die.net/man/3/explain_sethostname)** (3)
: explain **[sethostname](https://linux.die.net/man/2/sethostname)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDxW7ta0bPRsB4QK8n2Al9M&pixel=true) ![img](https://mktimg.kwcdn.com/material-image/69e2422b-391c-4b9c-a936-a799d7839702.png) ">![](https://aimg.kwcdn.com/upload_aimg/material_res/da88290c-664e-470c-be68-ae9ef78ec406.png.slim.png) ![img](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSSfVK7vgbv3Pg1AUkEAdFRrVoQG4oVpO5B20aceloZ-X70JB0HaWtwJrpagAlLJK9-BnsNRhV8r3-sSp-lnyHXqEt9Rg)