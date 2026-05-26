---
title: explain_dup2_or_die(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/explain_dup2_or_die"
---

# explain_dup2_or_die(3) - Linux man page

## Name

explain_dup2_or_die - duplicate a file descriptor and report errors

## Synopsis

#include <libexplain/dup2.h>  
void explain_dup2_or_die(int oldfd, int newfd);

## Description

The **explain_dup2_or_die** function is used to call the **[dup2](https://linux.die.net/man/2/dup2)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_dup2](https://linux.die.net/man/3/explain_dup2)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_dup2_or_die(oldfd, newfd);
  ```

*oldfd*

The oldfd, exactly as to be passed to the **[dup2](https://linux.die.net/man/2/dup2)** (2) system call.

*newfd*

The newfd, exactly as to be passed to the **[dup2](https://linux.die.net/man/2/dup2)** (2) system call.
Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[dup2](https://linux.die.net/man/2/dup2)** (2)

duplicate a file descriptor
**[explain_dup2](https://linux.die.net/man/3/explain_dup2)** (3)
: explain **[dup2](https://linux.die.net/man/2/dup2)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKf-eJViZl-FTQs1H9Nn0-s&pixel=true) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/c38e20c4-eb8b-4028-a427-e58aa1f233f7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/c38e20c4-eb8b-4028-a427-e58aa1f233f7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRHdu4wXpPa-GjbgF7OXXeHLKwDDyb5WWysU-TmmdZNzoRMYRQhQZgUq4Wqyf_5iFPD32GtQ-QocHMg9uWD9pQZYJ0P4A)