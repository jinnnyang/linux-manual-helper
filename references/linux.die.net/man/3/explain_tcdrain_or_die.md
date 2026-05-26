---
title: explain_tcdrain_or_die(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/explain_tcdrain_or_die"
---

# explain_tcdrain_or_die(3) - Linux man page

## Name

explain_tcdrain_or_die - Execute **[tcdrain](https://linux.die.net/man/3/tcdrain)** (3) and report errors

## Synopsis

#include <libexplain/tcdrain.h>  
void explain_tcdrain_or_die(int fildes);  
int explain_tcdrain_on_error(int fildes);

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEIMeIAd8CaIhtUy_3AahCE0&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ86iqsbERceCnw1RCnsqP1RpTEbbaYmH_jtHydnqVldJZtAy6oqm81DbOuJXk3tfhXq59kk-ujpqMXk8TG3nOSrS9EgQ)

The **explain_tcdrain_or_die** function is used to call the **[tcdrain](https://linux.die.net/man/3/tcdrain)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_tcdrain](https://linux.die.net/man/3/explain_tcdrain)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_tcdrain_on_error** function is used to call the **[tcdrain](https://linux.die.net/man/3/tcdrain)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_tcdrain](https://linux.die.net/man/3/explain_tcdrain)** (3) function, but still returns to the caller.

*fildes*

The fildes, exactly as to be passed to the **[tcdrain](https://linux.die.net/man/3/tcdrain)** (3) system call.

## Return Value

The **explain_tcdrain_or_die** function only returns on success, see **[tcdrain](https://linux.die.net/man/3/tcdrain)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_tcdrain_on_error** function always returns the value return by the wrapped **[tcdrain](https://linux.die.net/man/3/tcdrain)** (3) system call.

## Example

The **explain_tcdrain_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_tcdrain_or_die(fildes);
  ```

## See Also

**[tcdrain](https://linux.die.net/man/3/tcdrain)** (3)

: Execute **[tcdrain](https://linux.die.net/man/3/tcdrain)** (3)

**[explain_tcdrain](https://linux.die.net/man/3/explain_tcdrain)** (3)
: explain **[tcdrain](https://linux.die.net/man/3/tcdrain)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller,,,

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)