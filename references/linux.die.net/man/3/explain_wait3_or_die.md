---
title: explain_wait3_or_die(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/explain_wait3_or_die"
---

# explain_wait3_or_die(3) - Linux man page

## Name

explain_wait3_or_die - wait for process to change state and report errors

## Synopsis

#include <libexplain/wait3.h>  
void explain_wait3_or_die(int *status, int options, struct rusage *rusage);

## Description

The **explain_wait3_or_die** function is used to call the **[wait3](https://linux.die.net/man/2/wait3)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_wait3](https://linux.die.net/man/3/explain_wait3)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  int pid = explain_wait3_or_die(status, options, rusage);
  ```

*status*

The status, exactly as to be passed to the **[wait3](https://linux.die.net/man/2/wait3)** (2) system call.

*options*

The options, exactly as to be passed to the **[wait3](https://linux.die.net/man/2/wait3)** (2) system call.

*rusage*

The rusage, exactly as to be passed to the **[wait3](https://linux.die.net/man/2/wait3)** (2) system call.
Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[wait3](https://linux.die.net/man/2/wait3)** (2)

: wait for process to change state

**[explain_wait3](https://linux.die.net/man/3/explain_wait3)** (3)
: explain **[wait3](https://linux.die.net/man/2/wait3)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELO58n0ODBMJzPEU5KcIi08&pixel=true) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTl6vjD3VFxLr2rtoimZyss6nEDsjv5pLNCZcewiXVk9U4crGoV_vWR1aUQiYT0ZzOyR7kMR5-erIAhLZftL2W5-8xfEg)