---
title: "rquota(3): implement quotas on remote machines - Linux man page"
source: "https://linux.die.net/man/3/rquota"
---

# rquota(3) - Linux man page

## Name

rquota - implement quotas on remote machines

## Protocol

**/usr/include/rpcsvc/rquota.x**

## Description

The **rquota()** protocol inquires about quotas on remote machines. It is used in conjunction with NFS , since NFS itself does not implement quotas.

## Programming

**#include <rpcsvc/rquota.h>**

The following XDR routines are available in **librpcsvc** :

```
xdr_getquota_arg
xdr_getquota_rslt
xdr_rquota
```

## See Also

**[quota](https://linux.die.net/man/1/quota)** (1), **[quotactl](https://linux.die.net/man/2/quotactl)** (2)