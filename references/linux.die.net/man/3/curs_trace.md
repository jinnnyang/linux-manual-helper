---
title: "curs_trace(3): curses debugging routines - Linux man pagetemu"
source: "https://linux.die.net/man/3/curs_trace"
---

# curs_trace(3) - Linux man page

## Name

**_tracef** , **_tracedump** , **_traceattr** , **_traceattr2** , **_nc_tracebits** , **_tracechar** , **_tracechtype** , **_tracechtype2** , **_tracemouse** , **trace** - **curses** debugging routines

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELKjO1BaJEQUNZXbA7oJzcw&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/de1db43bbe1da28857a848372333e735.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/de1db43bbe1da28857a848372333e735.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ81DItN9Lc1eOJaX35Yhw31k4X3SXgE819YZziOChPekQgUkl3RS3-JX1jM9CxKbbQny4FBTKMw-jyrHJfxjgZy85BJQ)

**#include <curses.h>**

**void _tracef(const char *format, ...);  
void _tracedump(const char *label, WINDOW *win);  
char *_traceattr(attr_t attr);  
char *_traceattr2(int buffer, chtype ch);  
char *_nc_tracebits(void);  
char *_tracechar(int);  
char *_tracechtype(chtype ch);  
char *_tracechtype2(int buffer, chtype ch);  
char *_tracemouse(const MEVENT *event);  
void trace(const unsigned int param);**

## Description

The **trace** routines are used for debugging the ncurses libraries, as well as applications which use the ncurses libraries. These functions are normally available only with the debugging library *libncurses_g.a* , but may be compiled into any model (shared, static, profile) by defining the symbol **TRACE** .

The principal parts of this interface are the **trace** routine which selectively enables different tracing features, and the **_tracef** routine which writes formatted data to the *trace* file.

Calling **trace** with a nonzero parameter opens the file **trace** in the current directory for output. The parameter is formed by OR'ing values from the list of **TRACE_** *xxx* definitions in **<curses.h>** . These include:

TRACE_DISABLE
: turn off tracing.

TRACE_TIMES
: trace user and system times of updates.

TRACE_TPUTS
: trace tputs calls.

TRACE_UPDATE
: trace update actions, old & new screens.

TRACE_MOVE
: trace cursor movement and scrolling.

TRACE_CHARPUT
: trace all character outputs.

TRACE_ORDINARY
: trace all update actions. The old and new screen contents are written to the trace file for each refresh.

TRACE_CALLS
: trace all curses calls. The parameters for each call are traced, as well as return values.

TRACE_VIRTPUT
: trace virtual character puts, i.e., calls to **addch** .

TRACE_IEVENT
: trace low-level input processing, including timeouts.

TRACE_BITS
: trace state of TTY control bits.

TRACE_ICALLS
: trace internal/nested calls.

TRACE_CCALLS
: trace per-character calls.

TRACE_DATABASE
: trace read/write of terminfo/termcap data.

TRACE_ATTRS
: trace changes to video attributes and colors.

TRACE_MAXIMUM
: maximum trace level, enables all of the separate trace features.

Some tracing features are enabled whenever the **trace** parameter is nonzero. Some features overlap. The specific names are used as a guideline.

## Return Value

Routines which return a value are designed to be used as parameters to the **_tracef** routine.

## Portability

These functions are not part of the XSI interface. Some other curses implementations are known to have similar, undocumented features, but they are not compatible with ncurses.

## See Also

**curses** (3X).