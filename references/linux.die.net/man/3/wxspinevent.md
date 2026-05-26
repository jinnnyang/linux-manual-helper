---
title: wxspinevent(3) - Linux man page
source: "https://linux.die.net/man/3/wxspinevent"
---

# wxspinevent(3) - Linux man page

## Name

wxSpinEvent - See external documentation: wxSpinEvent.

## Description

See external documentation: wxSpinEvent.

> Use **wxEvtHandler:connect/3** with EventType::
> : *command_spinctrl_updated* , *spin_up* , *spin_down* ,
> 
> *spin*

See also the message variant **#wxSpin{** } event record type.

This class is derived (and can use functions) from:  
**wxNotifyEvent**  
**wxCommandEvent**  
**wxEvent**

## Data Types

> *wxSpinEvent()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

getPosition(This::wxSpinEvent()) -> integer()

> See external documentation.

setPosition(This::wxSpinEvent(), Pos::integer()) -> ok

> See external documentation.

## Authors

<>