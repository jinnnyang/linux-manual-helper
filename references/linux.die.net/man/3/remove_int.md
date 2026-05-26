---
title: remove_int(3) - Linux man page
source: "https://linux.die.net/man/3/remove_int"
---

# remove_int(3) - Linux man page

## Name

remove_int - Removes a timers. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void remove_int(void (*proc)());**

## Description

Removes a function from the list of user interrupt routines. At program termination, allegro_exit() does this automatically.

## See Also

***[install_int](https://linux.die.net/man/3/install_int)** (3)* , ***[install_int_ex](https://linux.die.net/man/3/install_int_ex)** (3)* , ***[remove_param_int](https://linux.die.net/man/3/remove_param_int)** (3)*