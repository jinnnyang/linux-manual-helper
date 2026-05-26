---
title: wxhelpevent(3) - Linux man page
source: "https://linux.die.net/man/3/wxhelpevent"
---

# wxhelpevent(3) - Linux man page

## Name

wxHelpEvent - See external documentation: wxHelpEvent.

## Description

See external documentation: wxHelpEvent.

> Use **wxEvtHandler:connect/3** with EventType::
> : *help* ,
> 
> *detailed_help*

See also the message variant **#wxHelp{** } event record type.

This class is derived (and can use functions) from:  
**wxEvent**

## Data Types

> *wxHelpEvent()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

getOrigin(This::wxHelpEvent()) -> Origin

> Types:
> : 
>   Origin = integer()

> See external documentation.  
> Origin is one of ?wxHelpEvent_Origin_Unknown | ?wxHelpEvent_Origin_Keyboard | ?wxHelpEvent_Origin_HelpButton

getPosition(This::wxHelpEvent()) -> {X::integer(), Y::integer()}

> See external documentation.

setOrigin(This::wxHelpEvent(), Origin) -> ok

> Types:
> : 
>   Origin = integer()

> See external documentation.  
> Origin is one of ?wxHelpEvent_Origin_Unknown | ?wxHelpEvent_Origin_Keyboard | ?wxHelpEvent_Origin_HelpButton

setPosition(This::wxHelpEvent(), Pos::{X::integer(), Y::integer()}) -> ok

> See external documentation.

## Authors

<>