---
title: "iv_quit(3): signal ivykis to exit main loop - Linux man page"
source: "https://linux.die.net/man/3/iv_quit"
---

# iv_quit(3) - Linux man page

## Name

iv_quit - signal ivykis to exit the main loop

## Synopsis

**#include <iv.h>**

**void iv_quit(void);**

## Description

**iv_quit** signals ivykis to exit the current thread's main loop.

If called from any callback function, **iv_quit** will cause the ***[iv_main](https://linux.die.net/man/3/iv_main)** (3)* function called from the current thread to return. It is not meant to be used casually.

## See Also

***[ivykis](https://linux.die.net/man/3/ivykis)** (3)* , ***[iv_examples](https://linux.die.net/man/3/iv_examples)** (3)*