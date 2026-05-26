---
title: tk_attachhwnd(3) - Linux man page
source: "https://linux.die.net/man/3/tk_attachhwnd"
---

# tk_attachhwnd(3) - Linux man page

## Name

Tk_GetHWND, Tk_AttachHWND - manage interactions between the Windows handle and an X window

## Synopsis

```
#include <tkPlatDecls.h>

 HWND
 Tk_GetHWND ( window )

Window
 Tk_AttachHWND ( tkwin, hwnd )
```

## Arguments

Window *window* (in)

X token for window.

Tk_Window *tkwin* (in)

Tk window for window.

HWND *hwnd* (in)

Windows HWND for window.

_________________________________________________________________

## Description

**Tk_GetHWND** returns the Windows HWND identifier for X Windows window given by *window* .

**Tk_AttachHWND** binds the Windows HWND identifier to the specified Tk_Window given by *tkwin* . It returns an X Windows window that encapsulates the HWND.

## Keywords

identifier, window