---
title: "capng_setpid(3): set working pid - Linux man page"
source: "https://linux.die.net/man/3/capng_setpid"
---

# capng_setpid(3) - Linux man page

## Name

capng_setpid - set working pid

## Synopsis

**#include <cap-ng.h>**

void capng_setpid(int pid);

## Description

capng_pid sets the working pid for capabilities operations. This is useful if you want to get the capabilities of a different process.

## Return Value

None.

## See Also

***[capng_get_caps_process](https://linux.die.net/man/3/capng_get_caps_process)** (3)* , ***[capabilities](https://linux.die.net/man/7/capabilities)** (7)*

## Author

Steve Grubb