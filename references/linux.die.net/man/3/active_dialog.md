---
title: active_dialog(3) - Linux man page
source: "https://linux.die.net/man/3/active_dialog"
---

# active_dialog(3) - Linux man page

## Name

active_dialog - Global pointer to the most recent activated dialog. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**extern DIALOG *active_dialog;**

## Description

Global pointer to the most recent activated dialog. This may be useful if an object needs to iterate through a list of all its siblings.

## See Also

***[do_dialog](https://linux.die.net/man/3/do_dialog)** (3)* , ***[init_dialog](https://linux.die.net/man/3/init_dialog)** (3)* , ***[broadcast_dialog_message](https://linux.die.net/man/3/broadcast_dialog_message)** (3)*