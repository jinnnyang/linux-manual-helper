---
title: mbksetautoackchld(3) - Linux man page
source: "https://linux.die.net/man/3/mbksetautoackchld"
---

# mbksetautoackchld(3) - Linux man page

## Name

mbksetautoackchld - Tells Alliance to automatically handle terminaison of child process.

## Synopsys

```
#include "mut.h"
void mbksetautoackchld( pid )
int pid;
```

## Parameter

*pid*

Process pid to automatically handle.

## Description

**mbksetautoackchld** provide a centralised way to catch terminated child process. Because some Alliance library can create a child process, and user application can do so, there must be a centralized way to get the exit status of process. If the programmer don't want to know the state of a child process, or if he don't want to know what is the terminaison code of such process, he must tells it to Alliance with this call. The programmer should never modify the handler of SIGCHLD.

## Return Value

**mbksetautoackchld** don't return value.

## See Also

**mbk** (1), **[mbkwaitpid](https://linux.die.net/man/3/mbkwaitpid)** (3).