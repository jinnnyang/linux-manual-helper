---
title: taia_unpack(3) - Linux man page
source: "https://linux.die.net/man/3/taia_unpack"
---

# taia_unpack(3) - Linux man page

## Name

taia_unpack - convert to external TAI64NA format

## Syntax

**#include <taia.h>**

extern int **taia_unpack** (const char* buf,struct taia* *t* );

## Description

taia_unpack converts a TAI64NA label from external TAI64NA format in *buf* to internal format in *t* .

## See Also

***[tai_unpack](https://linux.die.net/man/3/tai_unpack)** (3)* , ***[taia_pack](https://linux.die.net/man/3/taia_pack)** (3)*