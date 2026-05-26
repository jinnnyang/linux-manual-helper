---
title: explain_putc_or_die(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/explain_putc_or_die"
---

# explain_putc_or_die(3) - Linux man page

## Name

explain_putc_or_die - output of characters and report errors

## Synopsis

#include <libexplain/putc.h>  
void explain_putc_or_die(int c, FILE *fp);

## Description

The **explain_putc_or_die** function is used to call the **[putc](https://linux.die.net/man/3/putc)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_putc](https://linux.die.net/man/3/explain_putc)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_putc_or_die(c, fp);
  ```

*c*

The c, exactly as to be passed to the **[putc](https://linux.die.net/man/3/putc)** (3) system call.

*fp*

The fp, exactly as to be passed to the **[putc](https://linux.die.net/man/3/putc)** (3) system call.
Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[putc](https://linux.die.net/man/3/putc)** (3)

output of characters
**[explain_putc](https://linux.die.net/man/3/explain_putc)** (3)
: explain **[putc](https://linux.die.net/man/3/putc)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPdi32DSsYWsChHEeqW6_3o&pixel=true) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT0U6adBRTGk9Q-vazpFaPUkE1-qkuIiytrbotHxMql8rR4p3h1dsr-xwjg7ufCQBRlyrc85zgIX59Yh01xAyWhOdO8Jw)