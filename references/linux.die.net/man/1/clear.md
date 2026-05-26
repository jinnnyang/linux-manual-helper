---
title: "clear(1): clear terminal screen - Linux man page"
source: "https://linux.die.net/man/1/clear"
---

# clear(1) - Linux man page

## Name

**clear** - clear the terminal screen

## Synopsis

**clear**

## Description

**clear** clears your screen if this is possible. It looks in the environment for the terminal type and then in the **terminfo** database to figure out how to clear the screen.

**clear** ignores any command-line parameters that may be present.

## See Also

**[tput](https://linux.die.net/man/1/tput)** (1), **[terminfo](https://linux.die.net/man/5/terminfo)** (5)

This describes **ncurses** version 5.7 (patch 20090207).

## Referenced By

**[setterm](https://linux.die.net/man/1/setterm)** (1)