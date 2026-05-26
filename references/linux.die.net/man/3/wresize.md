---
title: "wresize(3): resize curses window - Linux man page"
source: "https://linux.die.net/man/3/wresize"
---

# wresize(3) - Linux man page

## Name

**wresize** - resize a curses window

## Synopsis

**#include <curses.h>**

**int wresize(WINDOW *win, int lines, int columns);**

## Description

The **wresize** function reallocates storage for an **ncurses** window to adjust its dimensions to the specified values. If either dimension is larger than the current values, the window's data is filled with blanks that have the current background rendition (as set by **wbkgndset** ) merged into them.

## Return Value

The function returns the integer **ERR** upon failure and **OK** on success. It will fail if either of the dimensions less than or equal to zero, or if an error occurs while (re)allocating memory for the window.

## Notes

The only restriction placed on the dimensions is that they be greater than zero. The dimensions are not compared to **curses** screen dimensions to simplify the logic of **resizeterm** . The caller must ensure that the window's dimensions fit within the actual screen dimensions.

## See Also

**resizeterm** (3X).

## Author

Thomas Dickey (from an equivalent function written in 1988 for BSD curses).