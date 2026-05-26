---
title: curs_ins_wch(3) - Linux man page
source: "https://linux.die.net/man/3/curs_ins_wch"
---

# curs_ins_wch(3) - Linux man page

## Name

**ins_wch** , **mvins_wch** , **mvwins_wch** , **wins_wch** - insert a complex character and rendition into a window

## Synopsis

#include <curses.h>

**int ins_wch(const cchar_t *** *wch* **);  
int wins_wch(WINDOW *** *win, const cchar_t *wch* **);  
int mvins_wch(int** *y, int x, const cchar_t *wch* **);  
int mvwins_wch(WINDOW *** *win, int y, int x, const cchar_t *wch* **);**

## Description

These routines, insert the complex character *wch* with rendition before the character under the cursor. All characters to the right of the cursor are moved one space to the right, with the possibility of the rightmost character on the line being lost. The insertion operation does not change the cursor position.

## Return Value

If successful, these functions return OK. If not, they return ERR.

## Errors

No errors are defined.

## See Also

**curses** (3X), **curs_insch** (3X).