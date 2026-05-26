---
title: key_led_flag(3) - Linux man page
source: "https://linux.die.net/man/3/key_led_flag"
---

# key_led_flag(3) - Linux man page

## Name

key_led_flag - Flag to prevent the keyboard LEDs from being updated. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**extern int key_led_flag;**

## Description

By default, the capslock, numlock, and scroll-lock keys toggle the keyboard LED indicators when they are pressed. If you are using these keys for input in your game (eg. capslock to fire) this may not be desirable, so you can clear this flag to prevent the LED's being updated.

## See Also

***[install_keyboard](https://linux.die.net/man/3/install_keyboard)** (3)* , ***[set_leds](https://linux.die.net/man/3/set_leds)** (3)*