---
title: wxsetcursorevent(3) - Linux man page
source: "https://linux.die.net/man/3/wxsetcursorevent"
---

# wxsetcursorevent(3) - Linux man page

## Name

wxSetCursorEvent - See external documentation: wxSetCursorEvent.

## Description

See external documentation: wxSetCursorEvent.

> Use **wxEvtHandler:connect/3** with EventType::
> 
> *set_cursor*

See also the message variant **#wxSetCursor{** } event record type.

This class is derived (and can use functions) from:  
**wxEvent**

## Data Types

> *wxSetCursorEvent()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

getCursor(This::wxSetCursorEvent()) -> wxCursor() (see module wxCursor)

> See external documentation.

getX(This::wxSetCursorEvent()) -> integer()

> See external documentation.

getY(This::wxSetCursorEvent()) -> integer()

> See external documentation.

hasCursor(This::wxSetCursorEvent()) -> bool()

> See external documentation.

setCursor(This::wxSetCursorEvent(), Cursor::wxCursor() (see module wxCursor)) -> ok

> See external documentation.

## Authors

<>