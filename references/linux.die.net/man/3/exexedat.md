---
title: exexedat(3) - Linux man page
source: "https://linux.die.net/man/3/exexedat"
---

# exexedat(3) - Linux man page

## Name

exexedat - Appending datafiles onto your executable. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**Example exexedat**

## Description

This program demonstrates how to access the contents of an Allegro datafile (created by the grabber utility) linked to the exe by the exedat tool. It is basically the exdata example with minor modifications.

You may ask: how do you compile, append and exec your program?

Answer: like this...

1) Compile your program like normal. Use the magic filenames with '#' to load your data where needed.

2) Once you compressed your program, run "exedat foo.exe data.dat"

3) Finally run your program.

Note that appending data to the end of binaries may not be portable accross all platforms supported by Allegro.

## See Also

***[datafile](https://linux.die.net/man/3/datafile)** (3)* , ***[end_of_main](https://linux.die.net/man/3/end_of_main)** (3)* , ***[allegro_error](https://linux.die.net/man/3/allegro_error)** (3)* , ***[allegro_init](https://linux.die.net/man/3/allegro_init)** (3)* , ***[allegro_message](https://linux.die.net/man/3/allegro_message)** (3)* , ***[blit](https://linux.die.net/man/3/blit)** (3)* , ***[font](https://linux.die.net/man/3/font)** (3)* , ***[install_keyboard](https://linux.die.net/man/3/install_keyboard)** (3)* , ***[line](https://linux.die.net/man/3/line)** (3)* , ***[load_datafile](https://linux.die.net/man/3/load_datafile)** (3)* , ***[makecol](https://linux.die.net/man/3/makecol)** (3)* , ***[readkey](https://linux.die.net/man/3/readkey)** (3)* , ***[screen](https://linux.die.net/man/3/screen)** (3)* , ***[set_color_conversion](https://linux.die.net/man/3/set_color_conversion)** (3)* , ***[set_gfx_mode](https://linux.die.net/man/3/set_gfx_mode)** (3)* , ***[set_palette](https://linux.die.net/man/3/set_palette)** (3)* , ***[textout_ex](https://linux.die.net/man/3/textout_ex)** (3)* , ***[unload_datafile](https://linux.die.net/man/3/unload_datafile)** (3)*