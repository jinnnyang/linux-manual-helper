---
title: "rkxfer(3): change current candidate - Linux man page"
source: "https://linux.die.net/man/3/rkxfer"
---

# rkxfer(3) - Linux man page

## Name

`RkXfer` - change the current candidate

## Synopsis

```
#include <canna/RK.h>
int RkXfer(cxnum, knum)
int cxnum;
int knum;
```

## Description

*RkXfer* sets the candidate with a specified candidate number *knum* as the current candidate. The candidate number must be 0 or greater but less than the highest candidate number in the current clause. The current clause does not change when a candidate number outside this range is specified.

## Return Value

If successful, this function moves the current candidate in the context and returns the candidate number after the move. It returns `0`, without doing anything, if it has been run in a nonconversion mode context.