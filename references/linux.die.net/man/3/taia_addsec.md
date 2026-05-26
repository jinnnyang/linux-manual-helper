---
title: "taia_addsec(3): add n seconds to struct taia - Linux man page"
source: "https://linux.die.net/man/3/taia_addsec"
---

# taia_addsec(3) - Linux man page

## Name

taia_addsec - add n seconds to a struct taia

## Syntax

**#include <taia.h>**

extern int **taia_addsec** (struct taia* *t* ,const struct taia* *s* , int *secs* );

## Description

**taia_addsec** adds *secs* seconds to *s* and writes the result to *t* . The inputs and output may overlap.

## See Also

***[taia_sub](https://linux.die.net/man/3/taia_sub)** (3)* , ***[taia_add](https://linux.die.net/man/3/taia_add)** (3)*