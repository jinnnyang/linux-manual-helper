---
title: wxpalettechangedevent(3) - Linux man page
source: "https://linux.die.net/man/3/wxpalettechangedevent"
---

# wxpalettechangedevent(3) - Linux man page

## Name

wxPaletteChangedEvent - See external documentation: wxPaletteChangedEvent.

## Description

See external documentation: wxPaletteChangedEvent.

> Use **wxEvtHandler:connect/3** with EventType::
> 
> *palette_changed*

See also the message variant **#wxPaletteChanged{** } event record type.

This class is derived (and can use functions) from:  
**wxEvent**

## Data Types

> *wxPaletteChangedEvent()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

setChangedWindow(This::wxPaletteChangedEvent(), Win::wxWindow() (see module wxWindow)) -> ok

> See external documentation.

getChangedWindow(This::wxPaletteChangedEvent()) -> wxWindow() (see module wxWindow)

> See external documentation.

## Authors

<>