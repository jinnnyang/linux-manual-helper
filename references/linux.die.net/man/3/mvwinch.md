---
title: "mvwinch(3): char/attribs from curses window - Linux man page"
source: "https://linux.die.net/man/3/mvwinch"
---

# mvwinch(3) - Linux man page

## Name

**inch** , **winch** , **mvinch** , **mvwinch** - get a character and attributes from a **curses** window

## Synopsis

**#include <curses.h>**

**chtype inch(void);  
chtype winch(WINDOW *win);  
chtype mvinch(int y, int x);  
chtype mvwinch(WINDOW *win, int y, int x);**

## Description

These routines return the character, of type **chtype** , at the current position in the named window. If any attributes are set for that position, their values are OR'ed into the value returned. Constants defined in **<curses.h>** can be used with the **&** (logical AND) operator to extract the character or attributes alone.

**Attributes**

The following bit-masks may be AND-ed with characters returned by **winch** .
: 
  ## Notes
  
  Note that all of these routines may be macros.

## Portability

These functions are described in the XSI Curses standard, Issue 4.

## See Also

**curses** (3X).

Comparable functions in the wide-character (ncursesw) library are described in **curs_in_wch** (3X).