---
title: "tai_add(3): add two struct tai - Linux man page"
source: "https://linux.die.net/man/3/tai_add"
---

# tai_add(3) - Linux man page

## Name

tai_add - add two struct tai

## Syntax

**#include <tai.h>**

extern int **tai_add** (struct tai* *t* ,const struct tai* *a* , const struct tai* *b* );

## Description

**tai_add** adds *a* to *b* and writes the result to *t* . The inputs and output may overlap.

## See Also

***[taia_add](https://linux.die.net/man/3/taia_add)** (3)* , ***[tai_sub](https://linux.die.net/man/3/tai_sub)** (3)*