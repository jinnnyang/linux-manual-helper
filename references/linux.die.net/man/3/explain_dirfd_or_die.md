---
title: explain_dirfd_or_die(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/explain_dirfd_or_die"
---

# explain_dirfd_or_die(3) - Linux man page

## Name

explain_dirfd_or_die - get directory stream file descriptor and report errors

## Synopsis

#include <libexplain/dirfd.h>  
int explain_dirfd_or_die(DIR *dir);  
int explain_dirfd_on_error(DIR *dir);

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKf-eJViZl-FTQs1H9Nn0-s&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSPPTTZ5IiSAP3n8mTqUOV_6NnBr6XHg4KSxxI1amqDBQiIpq4FMss4udsADhMBiEt62UpsfqOIFmLz0XcFgbTtmloWXg)

The **explain_dirfd_or_die** function is used to call the **[dirfd](https://linux.die.net/man/3/dirfd)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_dirfd](https://linux.die.net/man/3/explain_dirfd)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_dirfd_on_error** function is used to call the **[dirfd](https://linux.die.net/man/3/dirfd)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_dirfd](https://linux.die.net/man/3/explain_dirfd)** (3) function, but still returns to the caller.

*dir*

The dir, exactly as to be passed to the **[dirfd](https://linux.die.net/man/3/dirfd)** (3) system call.

## Return Value

The **explain_dirfd_or_die** function only returns on success, see **[dirfd](https://linux.die.net/man/3/dirfd)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_dirfd_on_error** function always returns the value return by the wrapped **[dirfd](https://linux.die.net/man/3/dirfd)** (3) system call.

## Example

The **explain_dirfd_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  int result = explain_dirfd_or_die(dir);
  ```

## See Also

**[dirfd](https://linux.die.net/man/3/dirfd)** (3)

: get directory stream file descriptor

**[explain_dirfd](https://linux.die.net/man/3/explain_dirfd)** (3)
: explain **[dirfd](https://linux.die.net/man/3/dirfd)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)