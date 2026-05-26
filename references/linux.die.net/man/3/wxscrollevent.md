---
title: wxscrollevent(3) - Linux man page
source: "https://linux.die.net/man/3/wxscrollevent"
---

# wxscrollevent(3) - Linux man page

## Name

wxScrollEvent - See external documentation: wxScrollEvent.

## Description

See external documentation: wxScrollEvent.

> Use **wxEvtHandler:connect/3** with EventType::
> : *scroll_top* , *scroll_bottom* , *scroll_lineup* , *scroll_linedown* , *scroll_pageup* , *scroll_pagedown* , *scroll_thumbtrack* , *scroll_thumbrelease* ,
> 
> *scroll_changed*

See also the message variant **#wxScroll{** } event record type.

This class is derived (and can use functions) from:  
**wxCommandEvent**  
**wxEvent**

## Data Types

> *wxScrollEvent()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

getOrientation(This::wxScrollEvent()) -> integer()

> See external documentation.

getPosition(This::wxScrollEvent()) -> integer()

> See external documentation.

## Authors

<>