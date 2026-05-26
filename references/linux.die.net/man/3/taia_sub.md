---
title: "taia_sub(3): subtract two struct taia - Linux man page"
source: "https://linux.die.net/man/3/taia_sub"
---

# taia_sub(3) - Linux man page

## Name

taia_sub - subtract two struct taia

## Syntax

**#include <taia.h>**

extern int **taia_sub** (struct taia* *t* ,const struct taia* *a* , const struct taia* *b* );

## Description

**taia_sub** subtracts *b* from *a* and writes the result to *t* . The inputs and output may overlap.

## See Also

***[tai_sub](https://linux.die.net/man/3/tai_sub)** (3)* , ***[taia_add](https://linux.die.net/man/3/taia_add)** (3)*

## Referenced By

**[taia_addsec](https://linux.die.net/man/3/taia_addsec)** (3)