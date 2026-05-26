---
title: "capng_save_state(3): internal library state - Linux man page"
source: "https://linux.die.net/man/3/capng_save_state"
---

# capng_save_state(3) - Linux man page

## Name

capng_save_state - get the internal library state

## Synopsis

**#include <cap-ng.h>**

void *capng_save_state(void);

## Description

capng_save_state is a function that returns a pointer to the internal state of the libcap-ng library. It should be considered opaque and not for alteration directly. This function should be used when you suspect a third party library may use libcap-ng also and want to make sure it doesn't alter something important. This function is not available in the python bindings.

## Return Value

This returns NULL on failure and a non-NULL pointer otherwise.

## See Also

***[capng_restore_state](https://linux.die.net/man/3/capng_restore_state)** (3)* , ***[capabilities](https://linux.die.net/man/7/capabilities)** (7)*

## Author

Steve Grubb