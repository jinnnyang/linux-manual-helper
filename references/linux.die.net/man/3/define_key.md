---
title: "define_key(3): define keycode - Linux man page"
source: "https://linux.die.net/man/3/define_key"
---

# define_key(3) - Linux man page

## Name

**define_key** - define a keycode

## Synopsis

**#include <curses.h>**

**int define_key(const char *definition, int keycode);**

## Description

This is an extension to the curses library. It permits an application to define keycodes with their corresponding control strings, so that the ncurses library will interpret them just as it would the predefined codes in the terminfo database.

If the given string is null, any existing definition for the keycode is removed. Similarly, if the given keycode is negative or zero, any existing string for the given definition is removed.

## Return Value

The keycode must be greater than zero, else ERR is returned.

## Portability

These routines are specific to ncurses. They were not supported on Version 7, BSD or System V implementations. It is recommended that any code depending on them be conditioned using NCURSES_VERSION.

## See Also

**keyok** (3X), **key_defined** (3X).

## Author

Thomas Dickey.