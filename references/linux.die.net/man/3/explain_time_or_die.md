---
title: explain_time_or_die(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/explain_time_or_die"
---

# explain_time_or_die(3) - Linux man page

## Name

explain_time_or_die - get time in seconds and report errors

## Synopsis

#include <libexplain/time.h>  
time_t explain_time_or_die(time_t *t);  
time_t explain_time_on_error(time_t *t);

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAvdxEEtRPmxk8OLdVOXt1o&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaReqnMtpzeyv4_fNW-JMHh6HOb9ygCB94g-tI8-g6td0QVKnJ5gu1frKh2SobMtLYheA7owiuU6QAPpfW7P9RLHWy5DIA)

The **explain_time_or_die** function is used to call the **[time](https://linux.die.net/man/2/time)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_time](https://linux.die.net/man/3/explain_time)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_time_on_error** function is used to call the **[time](https://linux.die.net/man/2/time)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_time](https://linux.die.net/man/3/explain_time)** (3) function, but still returns to the caller.

*t*

The t, exactly as to be passed to the **[time](https://linux.die.net/man/2/time)** (2) system call.

## Return Value

The **explain_time_or_die** function only returns on success, see **[time](https://linux.die.net/man/2/time)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_time_on_error** function always returns the value return by the wrapped **[time](https://linux.die.net/man/2/time)** (2) system call.

## Example

The **explain_time_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  time_t result =  explain_time_or_die (t);
  ```

## See Also

**[time](https://linux.die.net/man/2/time)** (2)

get time in seconds
**[explain_time](https://linux.die.net/man/3/explain_time)** (3)
: explain **[time](https://linux.die.net/man/2/time)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)