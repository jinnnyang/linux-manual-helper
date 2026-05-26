---
title: wxcontextmenuevent(3) - Linux man page
source: "https://linux.die.net/man/3/wxcontextmenuevent"
---

# wxcontextmenuevent(3) - Linux man page

## Name

wxContextMenuEvent - See external documentation: wxContextMenuEvent.

## Description

See external documentation: wxContextMenuEvent.

> Use **wxEvtHandler:connect/3** with EventType::
> 
> *context_menu*

See also the message variant **#wxContextMenu{** } event record type.

This class is derived (and can use functions) from:  
**wxCommandEvent**  
**wxEvent**

## Data Types

> *wxContextMenuEvent()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

getPosition(This::wxContextMenuEvent()) -> {X::integer(), Y::integer()}

> See external documentation.

setPosition(This::wxContextMenuEvent(), Pos::{X::integer(), Y::integer()}) -> ok

> See external documentation.

## Authors

<>