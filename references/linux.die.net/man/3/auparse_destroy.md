---
title: "auparse_destroy(3): release instance of parser - Linux man page"
source: "https://linux.die.net/man/3/auparse_destroy"
---

# auparse_destroy(3) - Linux man page

## Name

auparse_destroy - release instance of parser

## Synopsis

**#include <auparse.h>**

void auparse_destroy (auparse_state_t *au);

## Description

auparse_destroy frees all data structures and closes file descriptors.

## Return Value

None.

## See Also

***[auparse_init](https://linux.die.net/man/3/auparse_init)** (3)* , ***[auparse_reset](https://linux.die.net/man/3/auparse_reset)** (3)* .

## Author

Steve Grubb