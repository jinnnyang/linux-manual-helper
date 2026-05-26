---
title: explain_getgroups_or_die(3) - Linux man pagetemutemu
source: "https://linux.die.net/man/3/explain_getgroups_or_die"
---

# explain_getgroups_or_die(3) - Linux man page

## Name

explain_getgroups_or_die - get supplementary group IDs and report errors

## Synopsis

#include <libexplain/getgroups.h>  
void explain_getgroups_or_die(int data_size, gid_t *data);  
int explain_getgroups_on_error(int data_size, gid_t *data);

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENUnulPQNuEieEQMNnj9ejY&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQEdexy9DM8cnpJkiBiDpwyCKZ7bgO0DZ_eu8IORbuvK2s-k7QWdF37sPAYCNDMlQ5HHNcHuffLx3cj3HCEhOj1OdwB8Q)

The **explain_getgroups_or_die** function is used to call the **[getgroups](https://linux.die.net/man/2/getgroups)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_getgroups](https://linux.die.net/man/3/explain_getgroups)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_getgroups_on_error** function is used to call the **[getgroups](https://linux.die.net/man/2/getgroups)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_getgroups](https://linux.die.net/man/3/explain_getgroups)** (3) function, but still returns to the caller.

*data_size*
: The data_size, exactly as to be passed to the **[getgroups](https://linux.die.net/man/2/getgroups)** (2) system call.

*data*

The data, exactly as to be passed to the **[getgroups](https://linux.die.net/man/2/getgroups)** (2) system call.

## Return Value

The **explain_getgroups_or_die** function only returns on success, see **[getgroups](https://linux.die.net/man/2/getgroups)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_getgroups_on_error** function always returns the value return by the wrapped **[getgroups](https://linux.die.net/man/2/getgroups)** (2) system call.

## Example

The **explain_getgroups_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_getgroups_or_die(data_size, data);
  ```

## See Also

**[getgroups](https://linux.die.net/man/2/getgroups)** (2)

: get/set list of supplementary group IDs

**[explain_getgroups](https://linux.die.net/man/3/explain_getgroups)** (3)
: explain **[getgroups](https://linux.die.net/man/2/getgroups)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENUnulPQNuEieEQMNnj9ejY&pixel=true) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQjWxeGuYmBEgEHcNZxy98cW4qSB_FU1xiV6t9e9Tq23EN_tn51fz4emsXnVSNLEKRi9WWyI_gLUPwZI4RctT97JAySPg)