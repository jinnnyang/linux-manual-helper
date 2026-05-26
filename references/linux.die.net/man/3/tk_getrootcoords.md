---
title: tk_getrootcoords(3) - Linux man page
source: "https://linux.die.net/man/3/tk_getrootcoords"
---

# tk_getrootcoords(3) - Linux man page

## Name

Tk_GetRootCoords - Compute root-window coordinates of window

## Synopsis

```
#include <tk.h>

Tk_GetRootCoords ( tkwin, xPtr, yPtr )
```

## Arguments

Tk_Window *tkwin* (in)

Token for window.

int **xPtr* (out)

Pointer to location in which to store root-window x-coordinate corresponding to left edge of *tkwin* 's border.

int **yPtr* (out)

Pointer to location in which to store root-window y-coordinate corresponding to top edge of *tkwin* 's border.

_________________________________________________________________

## Description

This procedure scans through the structural information maintained by Tk to compute the root-window coordinates corresponding to the upper-left corner of *tkwin* 's border. If *tkwin* has no border, then **Tk_GetRootCoords** returns the root-window coordinates corresponding to location (0,0) in *tkwin* . **Tk_GetRootCoords** is relatively efficient, since it does not have to communicate with the X server.

## Keywords

coordinates, root window