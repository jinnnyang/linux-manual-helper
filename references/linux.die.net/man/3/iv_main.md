---
title: "iv_main(3): enter ivykis main loop - Linux man page"
source: "https://linux.die.net/man/3/iv_main"
---

# iv_main(3) - Linux man page

## Name

iv_main - enter the ivykis main loop

## Synopsis

**#include <iv.h>**

**void iv_main(void);**

## Description

**iv_main** enters the current thread's ivykis main loop.

The ivykis main loop consists of checking the status of the registered file descriptors, timers and tasks, and either calling callback functions corresponding to active objects, or blocking until an event arrives.

Each thread that wants to use ivykis must individually call **iv_main** to enter the ivykis main loop -- but only after having called ***[iv_init](https://linux.die.net/man/3/iv_init)** (3)* earlier.

## See Also

***[ivykis](https://linux.die.net/man/3/ivykis)** (3)* , ***[iv_examples](https://linux.die.net/man/3/iv_examples)** (3)* , ***[iv_quit](https://linux.die.net/man/3/iv_quit)** (3)*