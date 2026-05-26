---
title: rknext(3) - Linux man page
source: "https://linux.die.net/man/3/rknext"
---

# rknext(3) - Linux man page

## Name

`RkNext` - set the next candidate as the current candidate

## Synopsis

```
#include <canna/RK.h>
int RkNext(cxnum)
int cxnum;
```

## Description

*RkNext* sets the next candidate as the current candidate or, if the current candidate is the last candidate, moves to the first candidate.

## Return Value

If successful, this function moves the current candidate in the context and returns the current candidate number after the move. It returns `0`, without doing anything, if it has been run in a nonconversion mode context.