---
title: wxstyledtextevent(3) - Linux man page
source: "https://linux.die.net/man/3/wxstyledtextevent"
---

# wxstyledtextevent(3) - Linux man page

## Name

wxStyledTextEvent - See external documentation: wxStyledTextEvent.

## Description

See external documentation: wxStyledTextEvent.

> Use **wxEvtHandler:connect/3** with EventType::
> : *stc_change* , *stc_styleneeded* , *stc_charadded* , *stc_savepointreached* , *stc_savepointleft* , *stc_romodifyattempt* , *stc_key* , *stc_doubleclick* , *stc_updateui* , *stc_modified* , *stc_macrorecord* , *stc_marginclick* , *stc_needshown* , *stc_painted* , *stc_userlistselection* , *stc_uridropped* , *stc_dwellstart* , *stc_dwellend* , *stc_start_drag* , *stc_drag_over* , *stc_do_drop* , *stc_zoom* , *stc_hotspot_click* , *stc_hotspot_dclick* , *stc_calltip_click* ,
> 
> *stc_autocomp_selection*

See also the message variant **#wxStyledText{** } event record type.

This class is derived (and can use functions) from:  
**wxCommandEvent**  
**wxEvent**

## Data Types

> *wxStyledTextEvent()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

getPosition(This::wxStyledTextEvent()) -> integer()

> See external documentation.

getKey(This::wxStyledTextEvent()) -> integer()

> See external documentation.

getModifiers(This::wxStyledTextEvent()) -> integer()

> See external documentation.

getModificationType(This::wxStyledTextEvent()) -> integer()

> See external documentation.

getText(This::wxStyledTextEvent()) -> string()

> See external documentation.

getLength(This::wxStyledTextEvent()) -> integer()

> See external documentation.

getLinesAdded(This::wxStyledTextEvent()) -> integer()

> See external documentation.

getLine(This::wxStyledTextEvent()) -> integer()

> See external documentation.

getFoldLevelNow(This::wxStyledTextEvent()) -> integer()

> See external documentation.

getFoldLevelPrev(This::wxStyledTextEvent()) -> integer()

> See external documentation.

getMargin(This::wxStyledTextEvent()) -> integer()

> See external documentation.

getMessage(This::wxStyledTextEvent()) -> integer()

> See external documentation.

getWParam(This::wxStyledTextEvent()) -> integer()

> See external documentation.

getLParam(This::wxStyledTextEvent()) -> integer()

> See external documentation.

getListType(This::wxStyledTextEvent()) -> integer()

> See external documentation.

getX(This::wxStyledTextEvent()) -> integer()

> See external documentation.

getY(This::wxStyledTextEvent()) -> integer()

> See external documentation.

getDragText(This::wxStyledTextEvent()) -> string()

> See external documentation.

getDragAllowMove(This::wxStyledTextEvent()) -> bool()

> See external documentation.

getDragResult(This::wxStyledTextEvent()) -> WxDragResult

> Types:
> : 
>   WxDragResult = integer()

> See external documentation.  
> WxDragResult is one of ?wxDragError | ?wxDragNone | ?wxDragCopy | ?wxDragMove | ?wxDragLink | ?wxDragCancel

getShift(This::wxStyledTextEvent()) -> bool()

> See external documentation.

getControl(This::wxStyledTextEvent()) -> bool()

> See external documentation.

getAlt(This::wxStyledTextEvent()) -> bool()

> See external documentation.

## Authors

<>