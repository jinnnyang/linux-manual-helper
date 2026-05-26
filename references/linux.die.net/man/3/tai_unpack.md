---
title: "tai_unpack(3): convert to external TAI64 format - Linux man page"
source: "https://linux.die.net/man/3/tai_unpack"
---

# tai_unpack(3) - Linux man page

## Name

tai_unpack - convert to external TAI64 format

## Syntax

**#include <tai.h>**

extern int **tai_unpack** (const char* buf,struct tai* *t* );

## Description

tai_unpack converts a TAI64 label from external TAI64 format in *buf* to internal format in *t* .

## See Also

***[taia_unpack](https://linux.die.net/man/3/taia_unpack)** (3)* , ***[tai_pack](https://linux.die.net/man/3/tai_pack)** (3)*