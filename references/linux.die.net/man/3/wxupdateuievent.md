---
title: wxupdateuievent(3) - Linux man page
source: "https://linux.die.net/man/3/wxupdateuievent"
---

# wxupdateuievent(3) - Linux man page

## Name

wxUpdateUIEvent - See external documentation: wxUpdateUIEvent.

## Description

See external documentation: wxUpdateUIEvent.

> Use **wxEvtHandler:connect/3** with EventType::
> 
> *update_ui*

See also the message variant **#wxUpdateUI{** } event record type.

This class is derived (and can use functions) from:  
**wxCommandEvent**  
**wxEvent**

## Data Types

> *wxUpdateUIEvent()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

canUpdate(Win::wxWindow() (see module wxWindow)) -> bool()

> See external documentation.

check(This::wxUpdateUIEvent(), Check::bool()) -> ok

> See external documentation.

enable(This::wxUpdateUIEvent(), Enable::bool()) -> ok

> See external documentation.

show(This::wxUpdateUIEvent(), Show::bool()) -> ok

> See external documentation.

getChecked(This::wxUpdateUIEvent()) -> bool()

> See external documentation.

getEnabled(This::wxUpdateUIEvent()) -> bool()

> See external documentation.

getShown(This::wxUpdateUIEvent()) -> bool()

> See external documentation.

getSetChecked(This::wxUpdateUIEvent()) -> bool()

> See external documentation.

getSetEnabled(This::wxUpdateUIEvent()) -> bool()

> See external documentation.

getSetShown(This::wxUpdateUIEvent()) -> bool()

> See external documentation.

getSetText(This::wxUpdateUIEvent()) -> bool()

> See external documentation.

getText(This::wxUpdateUIEvent()) -> string()

> See external documentation.

getMode() -> WxUpdateUIMode

> Types:
> : 
>   WxUpdateUIMode = integer()

> See external documentation.  
> WxUpdateUIMode is one of ?wxUPDATE_UI_PROCESS_ALL | ?wxUPDATE_UI_PROCESS_SPECIFIED

getUpdateInterval() -> integer()

> See external documentation.

resetUpdateTime() -> ok

> See external documentation.

setMode(Mode::WxUpdateUIMode) -> ok

> Types:
> : 
>   WxUpdateUIMode = integer()

> See external documentation.  
> WxUpdateUIMode is one of ?wxUPDATE_UI_PROCESS_ALL | ?wxUPDATE_UI_PROCESS_SPECIFIED

setText(This::wxUpdateUIEvent(), Text::string()) -> ok

> See external documentation.

setUpdateInterval(UpdateInterval::integer()) -> ok

> See external documentation.

## Authors

<>