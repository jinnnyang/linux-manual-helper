---
title: install_param_int_ex(3) - Linux man page
source: "https://linux.die.net/man/3/install_param_int_ex"
---

# install_param_int_ex(3) - Linux man page

## Name

install_param_int_ex - Adds or modifies a timer with a customizable parameter. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int install_param_int_ex(void (*proc)(void *), void *param, int speed);**

## Description

Like install_int_ex(), but the callback routine will be passed a copy of the specified void pointer parameter. To disable the handler, use remove_param_int() instead of remove_int().

## See Also

***[install_timer](https://linux.die.net/man/3/install_timer)** (3)* , ***[remove_param_int](https://linux.die.net/man/3/remove_param_int)** (3)* , ***[install_param_int](https://linux.die.net/man/3/install_param_int)** (3)* , ***[install_int_ex](https://linux.die.net/man/3/install_int_ex)** (3)*