---
title: wxauimanagerevent(3) - Linux man page
source: "https://linux.die.net/man/3/wxauimanagerevent"
---

# wxauimanagerevent(3) - Linux man page

## Name

wxAuiManagerEvent - See external documentation: wxAuiManagerEvent.

## Description

See external documentation: wxAuiManagerEvent.

> Use **wxEvtHandler:connect/3** with EventType::
> : *aui_pane_button* , *aui_pane_close* , *aui_pane_maximize* , *aui_pane_restore* , *aui_render* ,
> 
> *aui_find_manager*

See also the message variant **#wxAuiManager{** } event record type.

This class is derived (and can use functions) from:  
**wxEvent**

## Data Types

> *wxAuiManagerEvent()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

setManager(This::wxAuiManagerEvent(), Mgr::wxAuiManager() (see module wxAuiManager)) -> ok

> See external documentation.

getManager(This::wxAuiManagerEvent()) -> wxAuiManager() (see module wxAuiManager)

> See external documentation.

setPane(This::wxAuiManagerEvent(), P::wxAuiPaneInfo() (see module wxAuiPaneInfo)) -> ok

> See external documentation.

getPane(This::wxAuiManagerEvent()) -> wxAuiPaneInfo() (see module wxAuiPaneInfo)

> See external documentation.

setButton(This::wxAuiManagerEvent(), B::integer()) -> ok

> See external documentation.

getButton(This::wxAuiManagerEvent()) -> integer()

> See external documentation.

setDC(This::wxAuiManagerEvent(), Pdc::wxDC() (see module wxDC)) -> ok

> See external documentation.

getDC(This::wxAuiManagerEvent()) -> wxDC() (see module wxDC)

> See external documentation.

veto(This::wxAuiManagerEvent()) -> ok

> Equivalent to **veto(This, [])** .

veto(This::wxAuiManagerEvent(), Options::[Option]) -> ok

> Types:
> : 
>   Option = {veto, bool()}

> See external documentation.

getVeto(This::wxAuiManagerEvent()) -> bool()

> See external documentation.

setCanVeto(This::wxAuiManagerEvent(), Can_veto::bool()) -> ok

> See external documentation.

canVeto(This::wxAuiManagerEvent()) -> bool()

> See external documentation.

## Authors

<>