---
title: "getpary(3): curses cursor/window coordinates - Linux man page"
source: "https://linux.die.net/man/3/getpary"
---

# getpary(3) - Linux man page

## Name

**getbegx** , **getbegy** , **getcurx** , **getcury** , **getmaxx** , **getmaxy** , **getparx** , **getpary** - get **curses** cursor and window coordinates

## Synopsis

**#include <curses.h>**

**int getbegx(WINDOW *win);  
int getbegy(WINDOW *win);  
int getcurx(WINDOW *win);  
int getcury(WINDOW *win);  
int getmaxx(WINDOW *win);  
int getmaxy(WINDOW *win);  
int getparx(WINDOW *win);  
int getpary(WINDOW *win);**

## Description

The **getbegy** and **getbegx** functions return the same data as **getbegyx** .

The **getcury** and **getcurx** functions return the same data as **getyx** .

The **getmaxy** and **getmaxx** functions return the same data as **getmaxyx** .

The **getpary** and **getparx** functions return the same data as **getparyx** .

## Return Value

These functions return an integer, or ERR if the window parameter is null.

## Notes

All of these interfaces are provided as macros and functions. The macros are suppressed (and only the functions provided) when **NCURSES_OPAQUE** is defined. The standard forms such as **getyx** must be implemented as macros, and (in this implementation) are defined in terms of the functions described here, to avoid reliance on internal details of the WINDOW structure.

## Portability

These functions were supported on Version 7, BSD or System V implementations.

## See Also

**curses** (3X), **curs_getyx** (3X), **curs_opaque** (3X)