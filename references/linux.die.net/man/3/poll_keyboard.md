---
title: poll_keyboard(3) - Linux man page
source: "https://linux.die.net/man/3/poll_keyboard"
---

# poll_keyboard(3) - Linux man page

## Name

poll_keyboard - Polls the keyboard. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int poll_keyboard();**

## Description

Wherever possible, Allegro will read the keyboard input asynchronously (ie. from inside an interrupt handler), but on some platforms that may not be possible, in which case you must call this routine at regular intervals to update the keyboard state variables.

To help you test your keyboard polling code even if you are programming on a platform that doesn't require it, after the first time that you call this function Allegro will switch into polling mode, so from that point onwards you will have to call this routine in order to get any keyboard input at all, regardless of whether the current driver actually needs to be polled or not.

The keypressed(), readkey(), and ureadkey() functions call poll_keyboard() automatically, so you only need to use this function when accessing the key[] array and key_shifts variable.

## Return Value

Returns zero on success, or a negative number on failure (ie. no keyboard driver installed).

## See Also

***[keyboard_needs_poll](https://linux.die.net/man/3/keyboard_needs_poll)** (3)* , ***[install_keyboard](https://linux.die.net/man/3/install_keyboard)** (3)* , ***[key](https://linux.die.net/man/3/key)** (3)* , ***[key_shifts](https://linux.die.net/man/3/key_shifts)** (3)* , ***[excamera](https://linux.die.net/man/3/excamera)** (3)* , ***[exsample](https://linux.die.net/man/3/exsample)** (3)* , ***[exstars](https://linux.die.net/man/3/exstars)** (3)*