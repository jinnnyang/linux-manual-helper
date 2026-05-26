---
title: remove_param_int(3) - Linux man page
source: "https://linux.die.net/man/3/remove_param_int"
---

# remove_param_int(3) - Linux man page

## Name

remove_param_int - Removes a timer with a customizable parameter. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void remove_param_int(void (*proc)(void *), void *param);**

## Description

Like remove_int(), but for use with timer callbacks that have parameter values. If there is more than one copy of the same callback active at a time, it identifies which one to remove by checking the parameter value (so you can't have more than one copy of a handler using an identical parameter).

## See Also

***[install_param_int](https://linux.die.net/man/3/install_param_int)** (3)* , ***[install_param_int_ex](https://linux.die.net/man/3/install_param_int_ex)** (3)* , ***[remove_int](https://linux.die.net/man/3/remove_int)** (3)*