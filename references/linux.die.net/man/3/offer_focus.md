---
title: offer_focus(3) - Linux man page
source: "https://linux.die.net/man/3/offer_focus"
---

# offer_focus(3) - Linux man page

## Name

offer_focus - Offers the input focus to a particular object. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int offer_focus(DIALOG *dialog, int obj, int *focus_obj, int force);**

## Description

Offers the input focus to a particular object. Normally the function sends the MSG_WANTFOCUS message to query whether the object is willing to accept the focus. However, passing any non-zero value as force argument instructs the function to authoritatively set the focus to the object.

## See Also

***[find_dialog_focus](https://linux.die.net/man/3/find_dialog_focus)** (3)*