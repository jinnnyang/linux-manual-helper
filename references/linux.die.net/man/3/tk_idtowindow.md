---
title: tk_idtowindow(3) - Linux man page
source: "https://linux.die.net/man/3/tk_idtowindow"
---

# tk_idtowindow(3) - Linux man page

## Name

Tk_IdToWindow - Find Tk's window information for an X window

## Synopsis

```
#include <tk.h>

 Tk_Window
 Tk_IdToWindow ( display, window )
```

## Arguments

Display **display* (in)

X display containing the window.

Window *window* (in)

X id for window.

_________________________________________________________________

## Description

Given an X window identifier and the X display it corresponds to, this procedure returns the corresponding Tk_Window handle. If there is no Tk_Window corresponding to *window* then NULL is returned.

## Keywords

X window id