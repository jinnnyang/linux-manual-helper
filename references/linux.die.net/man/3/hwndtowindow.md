---
title: hwndtowindow(3) - Linux man page
source: "https://linux.die.net/man/3/hwndtowindow"
---

# hwndtowindow(3) - Linux man page

## Name

Tk_HWNDToWindow - Find Tk's window information for a Windows window

## Synopsis

```
#include <tkPlatDecls.h>

 Tk_Window
 Tk_HWNDToWindow ( hwnd )
```

## Arguments

HWND *hwnd* (in)

Windows handle for the window.

_________________________________________________________________

## Description

Given a Windows HWND window identifier, this procedure returns the corresponding Tk_Window handle. If there is no Tk_Window corresponding to *hwnd* then NULL is returned.

## Keywords

Windows window id