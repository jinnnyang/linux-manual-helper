---
title: update_dialog(3) - Linux man page
source: "https://linux.die.net/man/3/update_dialog"
---

# update_dialog(3) - Linux man page

## Name

update_dialog - Low level function to update a dialog player. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int update_dialog(DIALOG_PLAYER *player);**

## Description

Updates the status of a dialog object returned by init_dialog(). Returns TRUE if the dialog is still active, or FALSE if it has terminated. Upon a return value of FALSE, it is up to you whether to call shutdown_dialog() or to continue execution. The object that requested the exit can be determined from the player->obj field.

## See Also

***[init_dialog](https://linux.die.net/man/3/init_dialog)** (3)*

## Referenced By

**[dialog_player](https://linux.die.net/man/3/dialog_player)** (3)