---
title: wxquerynewpaletteevent(3) - Linux man page
source: "https://linux.die.net/man/3/wxquerynewpaletteevent"
---

# wxquerynewpaletteevent(3) - Linux man page

## Name

wxQueryNewPaletteEvent - See external documentation: wxQueryNewPaletteEvent.

## Description

See external documentation: wxQueryNewPaletteEvent.

> Use **wxEvtHandler:connect/3** with EventType::
> 
> *query_new_palette*

See also the message variant **#wxQueryNewPalette{** } event record type.

This class is derived (and can use functions) from:  
**wxEvent**

## Data Types

> *wxQueryNewPaletteEvent()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

setPaletteRealized(This::wxQueryNewPaletteEvent(), Realized::bool()) -> ok

> See external documentation.

getPaletteRealized(This::wxQueryNewPaletteEvent()) -> bool()

> See external documentation.

## Authors

<>