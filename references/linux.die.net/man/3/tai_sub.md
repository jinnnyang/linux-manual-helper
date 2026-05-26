---
title: "tai_sub(3): subtract two struct tai - Linux man page"
source: "https://linux.die.net/man/3/tai_sub"
---

# tai_sub(3) - Linux man page

## Name

tai_sub - subtract two struct tai

## Syntax

**#include <tai.h>**

extern int **tai_sub** (struct tai* *t* ,const struct tai* *a* , const struct tai* *b* );

## Description

**tai_sub** subtracts *b* from *a* and writes the result to *t* . The inputs and output may overlap.

## See Also

***[taia_sub](https://linux.die.net/man/3/taia_sub)** (3)* , ***[tai_add](https://linux.die.net/man/3/tai_add)** (3)*