---
title: "delwin(3): create curses windows - Linux man pagetemu"
source: "https://linux.die.net/man/3/delwin"
---

# delwin(3) - Linux man page

## Name

**newwin** , **delwin** , **mvwin** , **subwin** , **derwin** , **mvderwin** , **dupwin** , **wsyncup** , **syncok** , **wcursyncup** , **wsyncdown** - create **curses** windows

## Synopsis

**#include <curses.h>**

**WINDOW *newwin(int nlines, int ncols, int begin_y, int begin_x);  
int delwin(WINDOW *win);  
int mvwin(WINDOW *win, int y, int x);  
WINDOW *subwin(WINDOW *orig, int nlines, int ncols, int begin_y, int begin_x);  
WINDOW *derwin(WINDOW *orig, int nlines, int ncols, int begin_y, int begin_x);  
int mvderwin(WINDOW *win, int par_y, int par_x);  
WINDOW *dupwin(WINDOW *win);  
void wsyncup(WINDOW *win);  
int syncok(WINDOW *win, bool bf);  
void wcursyncup(WINDOW *win);  
void wsyncdown(WINDOW *win);**

## Description

Calling **newwin** creates and returns a pointer to a new window with the given number of lines and columns. The upper left-hand corner of the window is at line *begin* _ *y* , column *begin* _ *x* . If either *nlines* or *ncols* is zero, they default to **LINES -** *begin* _ *y* and **COLS -** *begin* _ *x* . A new full-screen window is created by calling **newwin(0,0,0,0)** .

Calling **delwin** deletes the named window, freeing all memory associated with it (it does not actually erase the window's screen image). Subwindows must be deleted before the main window can be deleted.

Calling **mvwin** moves the window so that the upper left-hand corner is at position ( *x* , *y* ). If the move would cause the window to be off the screen, it is an error and the window is not moved. Moving subwindows is allowed, but should be avoided.

Calling **subwin** creates and returns a pointer to a new window with the given number of lines, *nlines* , and columns, *ncols* . The window is at position ( *begin* _ *y* , *begin* _ *x* ) on the screen. (This position is relative to the screen, and not to the window *orig* .) The window is made in the middle of the window *orig* , so that changes made to one window will affect both windows. The subwindow shares memory with the window *orig* . When using this routine, it is necessary to call **touchwin** or **touchline** on *orig* before calling **wrefresh** on the subwindow.

Calling **derwin** is the same as calling **subwin,** except that *begin* _ *y* and *begin* _ *x* are relative to the origin of the window *orig* rather than the screen. There is no difference between the subwindows and the derived windows.

Calling **mvderwin** moves a derived window (or subwindow) inside its parent window. The screen-relative parameters of the window are not changed. This routine is used to display different parts of the parent window at the same physical position on the screen.

Calling **dupwin** creates an exact duplicate of the window *win* .

Calling **wsyncup** touches all locations in ancestors of *win* that are changed in *win* . If **syncok** is called with second argument **TRUE** then **wsyncup** is called automatically whenever there is a change in the window.

The **wsyncdown** routine touches each location in *win* that has been touched in any of its ancestor windows. This routine is called by **wrefresh** , so it should almost never be necessary to call it manually.

The routine **wcursyncup** updates the current cursor position of all the ancestors of the window to reflect the current cursor position of the window.

## Return Value

Routines that return an integer return the integer **ERR** upon failure and **OK** (SVr4 only specifies "an integer value other than **ERR** ") upon successful completion.

Routines that return pointers return **NULL** on error.

X/Open defines no error conditions. In this implementation

: **delwin**
: returns an error if the window pointer is null, or if the window is the parent of another window.
: This implementation also maintains a list of windows, and checks that the pointer passed to **delwin** is one that it created, returning an error if it was not..
: **mvderwin**
: returns an error if the window pointer is null, or if some part of the window would be placed off-screen.
: **mvwin**
: returns an error if the window pointer is null, or if the window is really a pad, or if some part of the window would be placed off-screen.
: **syncok**
: returns an error if the window pointer is null.

## Notes

If many small changes are made to the window, the **wsyncup** option could degrade performance.

Note that **syncok** may be a macro.

## Bugs

The subwindow functions ( *subwin* , *derwin* , *mvderwin* , **wsyncup** , **wsyncdown** , **wcursyncup** , **syncok** ) are flaky, incompletely implemented, and not well tested.

The System V curses documentation is very unclear about what **wsyncup** and **wsyncdown** actually do. It seems to imply that they are only supposed to touch exactly those lines that are affected by ancestor changes. The language here, and the behavior of the **curses** implementation, is patterned on the XPG4 curses standard. The weaker XPG4 spec may result in slower updates.

## Portability

The XSI Curses standard, Issue 4 describes these functions.

## See Also

**curses** (3X), **curs_refresh** (3X), **curs_touch** (3X)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEOKzVdvSpB8tqT5BZt83C_0&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSD-jFZnLNcCwnyhODMKFTGlGtuPjjhWeXF4qORJwCbwdm0joT1ZhuEJxeywpMumYfvbcOO4UCDJvhGKbBosTeweiPdjw)