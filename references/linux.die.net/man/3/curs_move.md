---
title: "curs_move(3): move curses window cursor - Linux man page"
source: "https://linux.die.net/man/3/curs_move"
---

# curs_move(3) - Linux man page

## Name

**move** , **wmove** - move **curses** window cursor

## Synopsis

**#include <curses.h>**

**int move(int y, int x);  
int wmove(WINDOW *win, int y, int x);**

## Description

These routines move the cursor associated with the window to line *y* and column *x* . This routine does not move the physical cursor of the terminal until **refresh** is called. The position specified is relative to the upper left-hand corner of the window, which is (0,0).

## Return Value

These routines return **ERR** upon failure and OK (SVr4 specifies only "an integer value other than **ERR** ") upon successful completion.

Specifically, they return an error if the window pointer is null, or if the position is outside the window.

## Notes

Note that **move** may be a macro.

## Portability

These functions are described in the XSI Curses standard, Issue 4.

## See Also

**curses** (3X), **curs_refresh** (3X)