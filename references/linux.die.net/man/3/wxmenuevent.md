---
title: wxmenuevent(3) - Linux man page
source: "https://linux.die.net/man/3/wxmenuevent"
---

# wxmenuevent(3) - Linux man page

## Name

wxMenuEvent - See external documentation: wxMenuEvent.

## Description

See external documentation: wxMenuEvent.

> Use **wxEvtHandler:connect/3** with EventType::
> : *menu_open* , *menu_close* ,
> 
> *menu_highlight*

See also the message variant **#wxMenu{** } event record type.

This class is derived (and can use functions) from:  
**wxEvent**

## Data Types

> *wxMenuEvent()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

getMenu(This::wxMenuEvent()) -> wxMenu() (see module wxMenu)

> See external documentation.

getMenuId(This::wxMenuEvent()) -> integer()

> See external documentation.

isPopup(This::wxMenuEvent()) -> bool()

> See external documentation.

## Authors

<>