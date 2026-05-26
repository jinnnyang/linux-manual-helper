---
title: "rkgetyomi(3): reading of current clause - Linux man page"
source: "https://linux.die.net/man/3/rkgetyomi"
---

# rkgetyomi(3) - Linux man page

## Name

`RkGetYomi` - get the reading of the current clause

## Synopsis

```
#include <canna/RK.h>
int RkGetYomi(cxnum, yomi, maxyomi)
int cxnum;
unsigned char *yomi;
int maxyomi;
```

## Description

*RkGetYomi* gets the reading of the current clause and sets it in the area *yomi* . The resulting character string is truncated when its byte length exceeds *maxyomi* -1.

## Return Value

This function returns the length of the reading of the current clause, or returns `-1`, without doing anything, if it has been run in a nonconversion mode context.