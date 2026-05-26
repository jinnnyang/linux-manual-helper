---
title: capng_restore_state(3) - Linux man page
source: "https://linux.die.net/man/3/capng_restore_state"
---

# capng_restore_state(3) - Linux man page

## Name

capng_restore_state - set the internal library state

## Synopsis

**#include <cap-ng.h>**

void capng_restore_state(void **state);

## Description

capng_restore_state is a function that takes the state information previously saved by capng_save_state and restores the libraries internal state. This function is not available in the python bindings.

## Return Value

None.

## See Also

***[capng_save_state](https://linux.die.net/man/3/capng_save_state)** (3)* , ***[capabilities](https://linux.die.net/man/7/capabilities)** (7)*

## Author

Steve Grubb