---
title: "tai_pack(3): convert to external TAI64 format - Linux man page"
source: "https://linux.die.net/man/3/tai_pack"
---

# tai_pack(3) - Linux man page

## Name

tai_pack - convert to external TAI64 format

## Syntax

**#include <tai.h>**

extern int **tai_pack** (char* buf,const struct tai* *t* );

## Description

tai_pack converts a TAI64 label from internal format in *t* to external TAI64 format in *buf* .

See [http://cr.yp.to/libtai/tai64.html](http://cr.yp.to/libtai/tai64.html)

## See Also

***[taia_pack](https://linux.die.net/man/3/taia_pack)** (3)* , ***[tai_unpack](https://linux.die.net/man/3/tai_unpack)** (3)*