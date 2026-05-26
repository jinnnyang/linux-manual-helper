---
title: eaccess(3) - Linux man pagetemutemu
source: "https://linux.die.net/man/3/eaccess"
---

# eaccess(3) - Linux man page

## Name

euidaccess, eaccess - check effective user's permissions for a file

## Synopsis

```
#define _GNU_SOURCE             /* See  feature_test_macros (7) */#include
<unistd.h>
int euidaccess(const char *pathname, int mode);int eaccess(const char *pathname,
int mode);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAdzqu2QSqU97tBxp5w-ZcA&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRYI5iwzu4zWLuxpwERD8ghDrbC1UTzud6W1TC4Su0jT7uijI2khSkOrsRwdIKvxSB0DZE-_t99lnKnugdLPLI7C2B2eg) Like ***[access](https://linux.die.net/man/2/access)** (2)* , **euidaccess** () checks permissions and existence of the file identified by its argument *pathname* . However, whereas ***[access](https://linux.die.net/man/2/access)** (2)* , performs checks using the real user and group identifiers of the process, **euidaccess** () uses the effective identifiers.

*mode* is a mask consisting of one or more of **R_OK** , **W_OK** , **X_OK** and **F_OK** , with the same meanings as for ***[access](https://linux.die.net/man/2/access)** (2)* .

**eaccess** () is a synonym for **euidaccess** (), provided for compatibility with some other systems.

## Return Value

On success (all requested permissions granted), zero is returned. On error (at least one bit in *mode* asked for a permission that is denied, or some other error occurred), -1 is returned, and *errno* is set appropriately.

## Errors

As for ***[access](https://linux.die.net/man/2/access)** (2)* .

## Versions

The **eaccess** () function was added to glibc in version 2.4.

## Conforming to

These functions are nonstandard. Some other systems have an **eaccess** () function.

## Notes

*Warning* : Using this function to check a process's permissions on a file before performing some operation based on that information leads to race conditions: the file permissions may change between the two steps. Generally, it is safer just to attempt the desired operation and handle any permission error that occurs.

This function always dereferences symbolic links. If you need to check the permissions on a symbolic link, use ***[faccessat](https://linux.die.net/man/2/faccessat)** (2)* with the flags **AT_EACCESS** and **AT_SYMLINK_NOFOLLOW** .

## See Also

***[access](https://linux.die.net/man/2/access)** (2)* , ***[chmod](https://linux.die.net/man/2/chmod)** (2)* , ***[chown](https://linux.die.net/man/2/chown)** (2)* , ***[faccessat](https://linux.die.net/man/2/faccessat)** (2)* , ***[open](https://linux.die.net/man/2/open)** (2)* , ***[setgid](https://linux.die.net/man/2/setgid)** (2)* , ***[setuid](https://linux.die.net/man/2/setuid)** (2)* , ***[stat](https://linux.die.net/man/2/stat)** (2)* , ***[credentials](https://linux.die.net/man/7/credentials)** (7)* , ***[path_resolution](https://linux.die.net/man/7/path_resolution)** (7)* '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAdzqu2QSqU97tBxp5w-ZcA&pixel=true) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaROv7tGN_UJ1nfIPm26prKpLU-B_dj9WEt--ZJg2hnWdoZ8nhA5iOITDsengaDLovIQg2XroF56c6gp2D8N1XrRkfDl5Q)