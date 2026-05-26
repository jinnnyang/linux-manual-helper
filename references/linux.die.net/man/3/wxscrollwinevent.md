---
title: wxscrollwinevent(3) - Linux man page
source: "https://linux.die.net/man/3/wxscrollwinevent"
---

# wxscrollwinevent(3) - Linux man page

## Name

wxScrollWinEvent - See external documentation: wxScrollWinEvent.

## Description

See external documentation: wxScrollWinEvent.

> Use **wxEvtHandler:connect/3** with EventType::
> : *scrollwin_top* , *scrollwin_bottom* , *scrollwin_lineup* , *scrollwin_linedown* , *scrollwin_pageup* , *scrollwin_pagedown* , *scrollwin_thumbtrack* ,
> 
> *scrollwin_thumbrelease*

See also the message variant **#wxScrollWin{** } event record type.

This class is derived (and can use functions) from:  
**wxEvent**

## Data Types

> *wxScrollWinEvent()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

getOrientation(This::wxScrollWinEvent()) -> integer()

> See external documentation.

getPosition(This::wxScrollWinEvent()) -> integer()

> See external documentation.

## Authors

<>