---
title: rkstoreyomi(3) - Linux man page
source: "https://linux.die.net/man/3/rkstoreyomi"
---

# rkstoreyomi(3) - Linux man page

## Name

`RkStoreYomi` - change the reading of the current clause, reconverting the subsequent clauses

## Synopsis

```
#include <canna/RK.h>
int RkStoreYomi(cxnum, yomi, maxyomi)
int cxnum;
unsigned char *yomi;
int maxyomi;
```

## Description

*RkStoreYomi* changes the reading of the current clause to a specified reading, reconverting the subsequent clauses. It changes the reading *yomi* with a length of *maxyomi* bytes. The value of *maxyomi* must be adjusted to character boundaries in the EUC code.

## Return Value

This function returns the number of clauses after the change.