---
title: sockatmark(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/sockatmark"
---

# sockatmark(3) - Linux man page

## Name

sockatmark - determine whether socket is at out-of-band mark

## Synopsis

**#include <[sys/socket.h](https://linux.die.net/include/sys/socket.h)>**

**int sockatmark(int** *sockfd* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**sockatmark** (): _POSIX_C_SOURCE >= 200112L || _XOPEN_SOURCE >= 600

## Description

**sockatmark** () returns a value indicating whether or not the socket referred to by the file descriptor *sockfd* is at the out-of-band mark. If the socket is at the mark, then 1 is returned; if the socket is not at the mark, 0 is returned. This function does not remove the out-of-band mark.

## Return Value

A successful call to **sockatmark** () returns 1 if the socket is at the out-of-band mark, or 0 if it is not. On error, -1 is returned and *errno* is set to indicate the error.

## Errors

**EBADF**

*sockfd* is not a valid file descriptor.

**EINVAL**

*sockfd* is not a file descriptor to which **sockatmark** () can be applied.

## Versions

**sockatmark** () was added to glibc in version 2.2.4.

## Conforming To

POSIX.1-2001.

## Notes

If **sockatmark** () returns 1, then the out-of-band data can be read using the **MSG_OOB** flag of **[recv](https://linux.die.net/man/2/recv)** (2).

Out-of-band data is only supported on some stream socket protocols.

**sockatmark** () can safely be called from a handler for the **SIGURG** signal.

**sockatmark** () is implemented using the **SIOCATMARK ioctl** (2) operation.

## Bugs

Prior to glibc 2.4, **sockatmark** () did not work.

## Example

The following code can be used after receipt of a **SIGURG** signal to read (and discard) all data up to the mark, and then read the byte of data at the mark:

```
char buf[BUF_LEN];
 char oobdata;
 int atmark, s;

for (;;) {
     atmark = sockatmark(sockfd);
     if (atmark == -1) {
         perror("sockatmark");
         break;
     }

    if (atmark)
         break;

    s = read(sockfd, buf, BUF_LEN) <= 0);
     if (s == -1)
         perror("read");
     if (s <= 0)
         break;
 }

if (atmark == 1) {
     if (recv(sockfd, &oobdata, 1, MSG_OOB) == -1) {
         perror("recv");
         ...
     }
 }
```

## See Also

**[fcntl](https://linux.die.net/man/2/fcntl)** (2), **[recv](https://linux.die.net/man/2/recv)** (2), **[send](https://linux.die.net/man/2/send)** (2), **[tcp](https://linux.die.net/man/7/tcp)** (7)

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEP7k0sQ9_AHu-WHcxVXem4w&pixel=true) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR6a-57j2eLVgLYFRQx0v_yFfYP2iN4ge6TcpD3G_qA7VjQK3v_xQSBhFSMqYuuV5xs88wJ1FoOoS2z-kTDZUD0nb9wfw)