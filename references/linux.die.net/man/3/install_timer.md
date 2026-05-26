---
title: install_timer(3) - Linux man page
source: "https://linux.die.net/man/3/install_timer"
---

# install_timer(3) - Linux man page

## Name

install_timer - Installs the Allegro timer interrupt handler.

## Synopsis

**#include <allegro.h>**

**int install_timer();**

## Description

Installs the Allegro timer interrupt handler. You must do this before installing any user timer routines, and also before displaying a mouse pointer, playing FLI animations or MIDI music, and using any of the GUI routines.

## Return Value

Returns zero on success, or a negative number on failure (but you may decide not to check the return value as this function is very unlikely to fail).

## See Also

***[remove_timer](https://linux.die.net/man/3/remove_timer)** (3)* , ***[install_int](https://linux.die.net/man/3/install_int)** (3)*

## Referenced By

**[ex3buf](https://linux.die.net/man/3/ex3buf)** (3), **[ex3d](https://linux.die.net/man/3/ex3d)** (3), **[exaccel](https://linux.die.net/man/3/exaccel)** (3), **[exalpha](https://linux.die.net/man/3/exalpha)** (3), **[exblend](https://linux.die.net/man/3/exblend)** (3), **[excamera](https://linux.die.net/man/3/excamera)** (3), **[excustom](https://linux.die.net/man/3/excustom)** (3), **[exdbuf](https://linux.die.net/man/3/exdbuf)** (3), **[exflip](https://linux.die.net/man/3/exflip)** (3), **[exgui](https://linux.die.net/man/3/exgui)** (3), **[exkeys](https://linux.die.net/man/3/exkeys)** (3), **[exlights](https://linux.die.net/man/3/exlights)** (3), **[exmidi](https://linux.die.net/man/3/exmidi)** (3), **[exmouse](https://linux.die.net/man/3/exmouse)** (3), **[exrgbhsv](https://linux.die.net/man/3/exrgbhsv)** (3), **[exsample](https://linux.die.net/man/3/exsample)** (3), **[exscn3d](https://linux.die.net/man/3/exscn3d)** (3), **[exspline](https://linux.die.net/man/3/exspline)** (3), **[exsprite](https://linux.die.net/man/3/exsprite)** (3), **[exstars](https://linux.die.net/man/3/exstars)** (3), **[exstream](https://linux.die.net/man/3/exstream)** (3), **[exswitch](https://linux.die.net/man/3/exswitch)** (3), **[exsyscur](https://linux.die.net/man/3/exsyscur)** (3), **[extimer](https://linux.die.net/man/3/extimer)** (3), **[extrans](https://linux.die.net/man/3/extrans)** (3), **[exunicod](https://linux.die.net/man/3/exunicod)** (3), **[exupdate](https://linux.die.net/man/3/exupdate)** (3), **[exzbuf](https://linux.die.net/man/3/exzbuf)** (3), **[fli_timer](https://linux.die.net/man/3/fli_timer)** (3), **[install_int_ex](https://linux.die.net/man/3/install_int_ex)** (3), **[install_param_int](https://linux.die.net/man/3/install_param_int)** (3), **[install_param_int_ex](https://linux.die.net/man/3/install_param_int_ex)** (3), **[play_fli](https://linux.die.net/man/3/play_fli)** (3), **[play_memory_fli](https://linux.die.net/man/3/play_memory_fli)** (3), **[rest](https://linux.die.net/man/3/rest)** (3), **[rest_callback](https://linux.die.net/man/3/rest_callback)** (3), **[show_mouse](https://linux.die.net/man/3/show_mouse)** (3)