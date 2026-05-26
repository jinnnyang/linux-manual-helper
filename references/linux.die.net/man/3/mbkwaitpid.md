---
title: mbkwaitpid(3) - Linux man page
source: "https://linux.die.net/man/3/mbkwaitpid"
---

# mbkwaitpid(3) - Linux man page

## Name

mbkwaitpid - wait for the end of a particular child process.

## Synopsys

```
#include "mut.h"
int mbkwaitpid( pid, mode, status )
int pid;
int mode;
int ∗status;
```

## Parameter

*pid*

Process number to wait.

*mode*

If mode is set to 1, this function return only when the child process is terminated. Otherwise, function return immediatly.

*status*

If not NULL, the exit status of terminated child process.

## Description

**mbkwaitpid** provides a centralized way to catch terminated child process. Because some Alliance library can create a child process, and user application can do so, there must be a centralized way to get the exit status of process. The programmer should never modify the handler for SIGCHLD.

## Return Value

**mbkwaitpid** return 1 if child process is terminated, and 0 if isn't (case mode != 1 ).

## See Also

**mbk** (1), **mbksetautoackchld().**

## Referenced By

**[mbksetautoackchld](https://linux.die.net/man/3/mbksetautoackchld)** (3)