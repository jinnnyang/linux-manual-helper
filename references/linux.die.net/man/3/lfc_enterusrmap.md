---
title: lfc_enterusrmap(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/lfc_enterusrmap"
---

# lfc_enterusrmap(3) - Linux man page

## Name

lfc_enterusrmap - define a new user entry in Virtual Id table

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "lfc_api.h"**

**int lfc_enterusrmap (uid_t** *uid* **, char *** *username* **)**

## Description

**lfc_enterusrmap** defines a new user entry in Virtual Id table.

*uid*
: specifies the Virtual User Id. If the value is -1, the next available id is allocated.

*username*
: specifies the user name.

This function requires ADMIN privilege.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**EACCES**
: The caller does not have ADMIN privilege.

**EFAULT**
: *username* is a NULL pointer.

**EEXIST**
: User exists already.

**EINVAL**
: The length of *username* exceeds 255.

**SENOSHOST**
: Host unknown.

**SENOSSERV**
: Service unknown.

**SECOMERR**
: Communication error.

**ENSNACT**
: Name server is not running or is being shutdown.

## Referenced By

**[lfc-enterusrmap](https://linux.die.net/man/1/lfc-enterusrmap)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJ8aFTX9DeYwdcsrzfgwnyU&pixel=true) ![https://img.kwcdn.com/product/open/2024-03-25/1711335992085-a5bc0e77c0314067ae86d894fb71e50b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-03-25/1711335992085-a5bc0e77c0314067ae86d894fb71e50b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/a02ec990541b0560a05116ec9c9727a7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/a02ec990541b0560a05116ec9c9727a7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/5b611383-91b5-4e74-9b07-ca715b02fbf7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/5b611383-91b5-4e74-9b07-ca715b02fbf7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQXc6KU04GO8G7tXysXagc2fmVittxKrdePJTk3dTob9nBZLN6fIGZupnymvrWonUfFRI9PkXiAw9Wfr4DV3El5C6fskQ)