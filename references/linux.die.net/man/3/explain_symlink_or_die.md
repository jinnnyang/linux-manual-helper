---
title: explain_symlink_or_die(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/explain_symlink_or_die"
---

# explain_symlink_or_die(3) - Linux man page

## Name

explain_symlink_or_die - make a new name for a file and report errors

## Synopsis

#include <libexplain/symlink.h>  
void explain_symlink_or_die(const char *oldpath, const char *newpath);

## Description

The **explain_symlink_or_die** function is used to call the **[symlink](https://linux.die.net/man/2/symlink)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_symlink](https://linux.die.net/man/3/explain_symlink)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_symlink_or_die(oldpath, newpath);
  ```

*oldpath*

The oldpath, exactly as to be passed to the **[symlink](https://linux.die.net/man/2/symlink)** (2) system call.

*newpath*

The newpath, exactly as to be passed to the **[symlink](https://linux.die.net/man/2/symlink)** (2) system call.
Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[symlink](https://linux.die.net/man/2/symlink)** (2)

: make a new name for a file

**[explain_symlink](https://linux.die.net/man/3/explain_symlink)** (3)
: explain **[symlink](https://linux.die.net/man/2/symlink)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEFr78PgwVHQOz1k6nt42FPw&pixel=true) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTjJp_6h6TIKwxZo3K2gRBEPtBNUr-NuSQpQweie-2plQqiywMMi2xPt8A-FqnOqS44sXijceoKOLwWwkZkKvK3npx-Rw)