---
title: "taia_add(3): add two struct taia - Linux man page"
source: "https://linux.die.net/man/3/taia_add"
---

# taia_add(3) - Linux man page

## Name

taia_add - add two struct taia

## Syntax

**#include <taia.h>**

extern int **taia_add** (struct taia* *t* ,const struct taia* *a* , const struct taia* *b* );

## Description

**taia_add** adds *a* to *b* and writes the result to *t* . The inputs and output may overlap.

## See Also

***[tai_add](https://linux.die.net/man/3/tai_add)** (3)* , ***[taia_sub](https://linux.die.net/man/3/taia_sub)** (3)* , ***[taia_addsec](https://linux.die.net/man/3/taia_addsec)** (3)*