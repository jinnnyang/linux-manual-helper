---
title: rest(3) - Linux man page
source: "https://linux.die.net/man/3/rest"
---

# rest(3) - Linux man page

## Name

rest - Waits a specified number of milliseconds or yields CPU. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void rest(unsigned int time);**

## Description

This function waits for the specified number of milliseconds.

Passing 0 as parameter will not wait, but just yield. This can be useful in order to "play nice" with other processes. Other values will cause CPU time to be dropped on most platforms. This will look better to users, and also does things like saving battery power and making fans less noisy.

Note that calling this inside your active game loop is a bad idea, as you never know when the OS will give you the CPU back, so you could end up missing the vertical retrace and skipping frames. On the other hand, on multitasking operating systems it is good form to give up the CPU for a while if you will not be using it.

## See Also

***[install_timer](https://linux.die.net/man/3/install_timer)** (3)* , ***[rest_callback](https://linux.die.net/man/3/rest_callback)** (3)* , ***[vsync](https://linux.die.net/man/3/vsync)** (3)* , ***[d_yield_proc](https://linux.die.net/man/3/d_yield_proc)** (3)* , ***[exkeys](https://linux.die.net/man/3/exkeys)** (3)* , ***[exmidi](https://linux.die.net/man/3/exmidi)** (3)* , ***[exquat](https://linux.die.net/man/3/exquat)** (3)* , ***[exsample](https://linux.die.net/man/3/exsample)** (3)* , ***[exsprite](https://linux.die.net/man/3/exsprite)** (3)* , ***[extimer](https://linux.die.net/man/3/extimer)** (3)* , ***[extrans](https://linux.die.net/man/3/extrans)** (3)* , ***[exunicod](https://linux.die.net/man/3/exunicod)** (3)*