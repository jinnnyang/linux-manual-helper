---
title: wxidleevent(3) - Linux man page
source: "https://linux.die.net/man/3/wxidleevent"
---

# wxidleevent(3) - Linux man page

## Name

wxIdleEvent - See external documentation: wxIdleEvent.

## Description

See external documentation: wxIdleEvent.

> Use **wxEvtHandler:connect/3** with EventType::
> 
> *idle*

See also the message variant **#wxIdle{** } event record type.

This class is derived (and can use functions) from:  
**wxEvent**

## Data Types

> *wxIdleEvent()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

canSend(Win::wxWindow() (see module wxWindow)) -> bool()

> See external documentation.

getMode() -> WxIdleMode

> Types:
> : 
>   WxIdleMode = integer()

> See external documentation.  
> WxIdleMode is one of ?wxIDLE_PROCESS_ALL | ?wxIDLE_PROCESS_SPECIFIED

requestMore(This::wxIdleEvent()) -> ok

> Equivalent to **requestMore(This, [])** .

requestMore(This::wxIdleEvent(), Options::[Option]) -> ok

> Types:
> : 
>   Option = {needMore, bool()}

> See external documentation.

moreRequested(This::wxIdleEvent()) -> bool()

> See external documentation.

setMode(Mode::WxIdleMode) -> ok

> Types:
> : 
>   WxIdleMode = integer()

> See external documentation.  
> WxIdleMode is one of ?wxIDLE_PROCESS_ALL | ?wxIDLE_PROCESS_SPECIFIED

## Authors

<>