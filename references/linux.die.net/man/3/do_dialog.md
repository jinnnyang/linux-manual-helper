---
title: do_dialog(3) - Linux man page
source: "https://linux.die.net/man/3/do_dialog"
---

# do_dialog(3) - Linux man page

## Name

do_dialog - Basic dialog manager function. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int do_dialog(DIALOG *dialog, int focus_obj);**

## Description

The basic dialog manager function. This displays a dialog (an array of dialog objects, terminated by one with a NULL dialog procedure), and sets the input focus to the focus_obj (-1 if you don't want anything to have the focus). It interprets user input and dispatches messages as they are required, until one of the dialog procedures tells it to close the dialog, at which point it returns the index of the object that caused it to exit, or until ESC is pressed, at which point it returns -1.

## See Also

***[popup_dialog](https://linux.die.net/man/3/popup_dialog)** (3)* , ***[init_dialog](https://linux.die.net/man/3/init_dialog)** (3)* , ***[centre_dialog](https://linux.die.net/man/3/centre_dialog)** (3)* , ***[set_dialog_color](https://linux.die.net/man/3/set_dialog_color)** (3)* , ***[find_dialog_focus](https://linux.die.net/man/3/find_dialog_focus)** (3)* , ***[excustom](https://linux.die.net/man/3/excustom)** (3)* , ***[exgui](https://linux.die.net/man/3/exgui)** (3)* , ***[exrgbhsv](https://linux.die.net/man/3/exrgbhsv)** (3)*

## Referenced By

**[active_dialog](https://linux.die.net/man/3/active_dialog)** (3)