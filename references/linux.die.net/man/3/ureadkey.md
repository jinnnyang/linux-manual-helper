---
title: ureadkey(3) - Linux man page
source: "https://linux.die.net/man/3/ureadkey"
---

# ureadkey(3) - Linux man page

## Name

ureadkey - Returns the next unicode character from the keyboard buffer. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int ureadkey(int *scancode);**

## Description

Returns the next character from the keyboard buffer, in Unicode format. If the buffer is empty, it waits until a key is pressed. You can see if there are queued keypresses with keypressed(). The return value contains the Unicode value of the key, and if not NULL, the pointer argument will be set to the scancode. Unlike readkey(), this function is able to return character values greater than 255. Example:

```
int val, scancode;
...
val = ureadkey(&scancode);
if (val == 0x00F1)
   allegro_message("You pressed n with tilde\n");

if (val == 0x00DF)
   allegro_message("You pressed sharp s\n");
```

You should be able to find Unicode character maps at [http://www.unicode.org/](http://www.unicode.org/). Remember that on DOS you must specify a custom keyboard map (like those found in 'keyboard.dat') usually with the help of a configuration file specifying the language mapping (keyboard variable in system section of 'allegro.cfg'), or you will get the default US keyboard mapping.

## See Also

***[install_keyboard](https://linux.die.net/man/3/install_keyboard)** (3)* , ***[readkey](https://linux.die.net/man/3/readkey)** (3)* , ***[keypressed](https://linux.die.net/man/3/keypressed)** (3)* , ***[clear_keybuf](https://linux.die.net/man/3/clear_keybuf)** (3)* , ***[simulate_ukeypress](https://linux.die.net/man/3/simulate_ukeypress)** (3)* , ***[exkeys](https://linux.die.net/man/3/exkeys)** (3)*

## Referenced By

**[keyboard_callback](https://linux.die.net/man/3/keyboard_callback)** (3), **[keyboard_ucallback](https://linux.die.net/man/3/keyboard_ucallback)** (3), **[set_keyboard_rate](https://linux.die.net/man/3/set_keyboard_rate)** (3)