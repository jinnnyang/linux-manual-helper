---
title: "lfc_aborttrans(3): abort transaction - Linux man pagetemu"
source: "https://linux.die.net/man/3/lfc_aborttrans"
---

# lfc_aborttrans(3) - Linux man page

## Name

lfc_aborttrans - abort a transaction

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "lfc_api.h"**

**int lfc_aborttrans (void)**

## Description

**lfc_aborttrans** aborts a transaction. A ROLLBACK is executed for all updates done since **lfc_starttrans** . The connection to the Name Server is closed.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**SENOSHOST**
: Host unknown.

**SENOSSERV**
: Service unknown.

**SECOMERR**
: Communication error.

**ENSNACT**
: Name server is not running or is being shutdown.

## See Also

*****[lfc_endtrans](https://linux.die.net/man/3/lfc_endtrans)** (3)*** , *****[lfc_starttrans](https://linux.die.net/man/3/lfc_starttrans)** (3)*** rwvf+!3=716624%9aihwc)!72029072'9efotm(&2006545?&>`dopb/%7=73!9sqrm(&2004521;&>`dopb/%5bgipf+!3=21>0;:%9aihwc)!7251912?'9efotm(&2043112?&>5333737$&03211>:6*>ptpf/%72?7temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBROw2ao3Gj9lHfzKEIIBPw&pixel=true) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRmnpA66xs215R3fZOJkRpyihtGmwiQp2WMy2EJ3TDGcipWmD4OJpAFkn6bu3Mm0DmptwOw8Xqt8nA9zeDfClQ-frr33Q)