---
title: "allegro_icon(3): Pointer to Allegro X11 icon - Linux man page"
source: "https://linux.die.net/man/3/allegro_icon"
---

# allegro_icon(3) - Linux man page

## Name

allegro_icon - Pointer to the Allegro X11 icon.

## Synopsis

**#include <allegro.h>**

**extern void *allegro_icon;**

## Description

This is a pointer to the Allegro X11 icon, which is in the format of standard .xpm bitmap data. You do not normally have to bother with this at all: you can use the xfixicon.sh utility from the tools/x11 directory to convert a true colour bitmap to a C file that you only need to link with your own code to set the icon.