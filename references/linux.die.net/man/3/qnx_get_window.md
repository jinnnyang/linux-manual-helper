---
title: qnx_get_window(3) - Linux man page
source: "https://linux.die.net/man/3/qnx_get_window"
---

# qnx_get_window(3) - Linux man page

## Name

qnx_get_window - Retrieves a handle to the window used by Allegro.

## Synopsis

**#include <allegro.h>**

**PtWidget_t qnx_get_window(void);**

## Description

Retrieves a handle to the window used by Allegro. Note that Allegro uses an underlying window even though you don't set any graphics mode, unless you have installed the neutral system driver (SYSTEM_NONE).