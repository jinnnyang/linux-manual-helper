---
title: curs_insch(3) - Linux man page
source: "https://linux.die.net/man/3/curs_insch"
---

# curs_insch(3) - Linux man page

## Name

**insch** , **winsch** , **mvinsch** , **mvwinsch** - insert a character before cursor in a **curses** window

## Synopsis

**#include <curses.h>**

**int insch(chtype ch);  
int winsch(WINDOW *win, chtype ch);  
int mvinsch(int y, int x, chtype ch);  
int mvwinsch(WINDOW *win, int y, int x, chtype ch);**

## Description

These routines insert the character *ch* before the character under the cursor. All characters to the right of the cursor are moved one space to the right, with the possibility of the rightmost character on the line being lost. The insertion operation does not change the cursor position.

## Return Value

All routines that return an integer return **ERR** upon failure and OK (SVr4 specifies only "an integer value other than **ERR** ") upon successful completion, unless otherwise noted in the preceding routine descriptions.

## Notes

These routines do not necessarily imply use of a hardware insert character feature.

Note that **insch** , **mvinsch** , and **mvwinsch** may be macros.

## Portability

These functions are described in the XSI Curses standard, Issue 4.

## See Also

**curses** (3X).

Comparable functions in the wide-character (ncursesw) library are described in **curs_ins_wch** (3X).