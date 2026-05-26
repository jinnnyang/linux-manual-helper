---
title: "xtprocessevent(3): query/process events/input - Linux man page"
source: "https://linux.die.net/man/3/xtprocessevent"
---

# xtprocessevent(3) - Linux man page

## Name

XtNextEvent, XtPending, XtPeekEvent, XtProcessEvent, XtMainLoop - query and process events and input

## Syntax

void XtNextEvent(XEvent * *event_return* );

Boolean XtPeekEvent(XEvent * *event_return* );
Boolean XtPending(void);
void XtProcessEvent(XtInputMask *mask* );
void XtMainLoop(void);

## Arguments

*event*

Specifies a pointer to the event structure that is to be dispatched to the appropriate event handler.
*event_return*
: Returns the event information to the specified event structure.

*mask*

Specifies what types of events to process. The mask is the bitwise inclusive OR of any combination of *XtIMXEvent* , *XtIMTimer* , *XtIMAlternateInput* , and *XtIMSignal* . As a convenience, the X Toolkit defines the symbolic name *XtIMAll* to be the bitwise inclusive OR of all event types.

## Description

*XtNextEvent* has been replaced by *XtAppNextEvent* .

*XtPeekEvent* has been replaced by *XtAppPeekEvent* .

*XtPending* has been replaced by *XtAppPending* .

*XtProcessEvent* has been replaced by *XtAppProcessEvent* .

*XtMainLoop* has been replaced by *XtAppMainLoop* .

## See Also

**XtAppNextEvent** (3xt), **[xtapppending](https://linux.die.net/man/3/xtapppending)** (3), **[xtapppeekevent](https://linux.die.net/man/3/xtapppeekevent)** (3), **[xtappprocessevent](https://linux.die.net/man/3/xtappprocessevent)** (3), **[xtappmainloop](https://linux.die.net/man/3/xtappmainloop)** (3) *  
X Toolkit Intrinsics - C Language Interface  
Xlib - C Language X Interface*