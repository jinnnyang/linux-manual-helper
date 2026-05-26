---
title: taia_pack(3) - Linux man page
source: "https://linux.die.net/man/3/taia_pack"
---

# taia_pack(3) - Linux man page

## Name

taia_pack - convert to external TAI64NA format

## Syntax

**#include <taia.h>**

extern int **taia_pack** (char* buf,const struct taia* *t* );

## Description

taia_pack converts a TAI64NA label from internal format in *t* to external TAI64NA format in *buf* .

See [http://cr.yp.to/libtai/tai64.html](http://cr.yp.to/libtai/tai64.html)

## See Also

***[tai_pack](https://linux.die.net/man/3/tai_pack)** (3)* , ***[taia_unpack](https://linux.die.net/man/3/taia_unpack)** (3)*