---
title: wxnavigationkeyevent(3) - Linux man page
source: "https://linux.die.net/man/3/wxnavigationkeyevent"
---

# wxnavigationkeyevent(3) - Linux man page

## Name

wxNavigationKeyEvent - See external documentation: wxNavigationKeyEvent.

## Description

See external documentation: wxNavigationKeyEvent.

> Use **wxEvtHandler:connect/3** with EventType::
> 
> *navigation_key*

See also the message variant **#wxNavigationKey{** } event record type.

This class is derived (and can use functions) from:  
**wxEvent**

## Data Types

> *wxNavigationKeyEvent()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

getDirection(This::wxNavigationKeyEvent()) -> bool()

> See external documentation.

setDirection(This::wxNavigationKeyEvent(), BForward::bool()) -> ok

> See external documentation.

isWindowChange(This::wxNavigationKeyEvent()) -> bool()

> See external documentation.

setWindowChange(This::wxNavigationKeyEvent(), BIs::bool()) -> ok

> See external documentation.

isFromTab(This::wxNavigationKeyEvent()) -> bool()

> See external documentation.

setFromTab(This::wxNavigationKeyEvent(), BIs::bool()) -> ok

> See external documentation.

getCurrentFocus(This::wxNavigationKeyEvent()) -> wxWindow() (see module wxWindow)

> See external documentation.

setCurrentFocus(This::wxNavigationKeyEvent(), Win::wxWindow() (see module wxWindow)) -> ok

> See external documentation.

## Authors

<>