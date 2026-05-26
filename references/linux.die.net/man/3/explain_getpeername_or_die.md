---
title: explain_getpeername_or_die(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/explain_getpeername_or_die"
---

# explain_getpeername_or_die(3) - Linux man page

## Name

explain_getpeername_or_die - get name of peer socket and report errors

## Synopsis

#include <libexplain/getpeername.h>  
void explain_getpeername_or_die(int fildes, struct sockaddr *sock_addr, socklen_t *sock_addr_size);

## Description

The **explain_getpeername_or_die** function is used to call the **[getpeername](https://linux.die.net/man/2/getpeername)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_getpeername](https://linux.die.net/man/3/explain_getpeername)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  struct sockadd sock_addr;
  socklen_t sock_addr_size = sizeof(sock_addr);
  explain_getpeername_or_die(fildes, &sock_addr, &sock_addr_size);
  ```

*fildes*

The fildes, exactly as to be passed to the **[getpeername](https://linux.die.net/man/2/getpeername)** (2) system call.
*sock_addr*
: The sock_addr, exactly as to be passed to the **[getpeername](https://linux.die.net/man/2/getpeername)** (2) system call.

*sock_addr_size*
: The sock_addr_size, exactly as to be passed to the **[getpeername](https://linux.die.net/man/2/getpeername)** (2) system call.

Returns:
: This function only returns on success, see **[getpeername](https://linux.die.net/man/2/getpeername)** (2) for more information. On failure, prints an explanation and exits.

## See Also

**[getpeername](https://linux.die.net/man/2/getpeername)** (2)

: get name of connected peer socket

**[explain_getpeername](https://linux.die.net/man/3/explain_getpeername)** (3)
: explain **[getpeername](https://linux.die.net/man/2/getpeername)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENUnulPQNuEieEQMNnj9ejY&pixel=true) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/a02ec990541b0560a05116ec9c9727a7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/a02ec990541b0560a05116ec9c9727a7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/c7840b08-0ba8-42b4-8f1d-334cb461a88e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/c7840b08-0ba8-42b4-8f1d-334cb461a88e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQQhckB0qk6gn_uG9K2Oz6vkISQvRSSJEFrJ4QSgw3DZ2W8XoMDQ3U-0lVcXoJcGMhbLFWwSd7nXYnF2Blh2kqETezAIw)