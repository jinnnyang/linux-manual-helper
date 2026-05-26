---
title: tcl_sleep(3) - Linux man page
source: "https://linux.die.net/man/3/tcl_sleep"
---

# tcl_sleep(3) - Linux man page

## Name

Tcl_Sleep - delay execution for a given number of milliseconds

## Synopsis

```
#include <tcl.h>

Tcl_Sleep ( ms )
```

## Arguments

int *ms* (in)

Number of milliseconds to sleep.

_________________________________________________________________

## Description

This procedure delays the calling process by the number of milliseconds given by the *ms* parameter and returns after that time has elapsed. It is typically used for things like flashing a button, where the delay is short and the application need not do anything while it waits. For longer delays where the application needs to respond to other events during the delay, the procedure **Tcl_CreateTimerHandler** should be used instead of **Tcl_Sleep** .

## Keywords

sleep, time, wait