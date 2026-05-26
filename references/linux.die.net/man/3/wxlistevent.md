---
title: wxlistevent(3) - Linux man page
source: "https://linux.die.net/man/3/wxlistevent"
---

# wxlistevent(3) - Linux man page

## Name

wxListEvent - See external documentation: wxListEvent.

## Description

See external documentation: wxListEvent.

> Use **wxEvtHandler:connect/3** with EventType::
> : *command_list_begin_drag* , *command_list_begin_rdrag* , *command_list_begin_label_edit* , *command_list_end_label_edit* , *command_list_delete_item* , *command_list_delete_all_items* , *command_list_key_down* , *command_list_insert_item* , *command_list_col_click* , *command_list_col_right_click* , *command_list_col_begin_drag* , *command_list_col_dragging* , *command_list_col_end_drag* , *command_list_item_selected* , *command_list_item_deselected* , *command_list_item_right_click* , *command_list_item_middle_click* , *command_list_item_activated* , *command_list_item_focused* ,
> 
> *command_list_cache_hint*

See also the message variant **#wxList{** } event record type.

This class is derived (and can use functions) from:  
**wxNotifyEvent**  
**wxCommandEvent**  
**wxEvent**

## Data Types

> *wxListEvent()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

getCacheFrom(This::wxListEvent()) -> integer()

> See external documentation.

getCacheTo(This::wxListEvent()) -> integer()

> See external documentation.

getKeyCode(This::wxListEvent()) -> integer()

> See external documentation.

getIndex(This::wxListEvent()) -> integer()

> See external documentation.

getColumn(This::wxListEvent()) -> integer()

> See external documentation.

getPoint(This::wxListEvent()) -> {X::integer(), Y::integer()}

> See external documentation.

getLabel(This::wxListEvent()) -> string()

> See external documentation.

getText(This::wxListEvent()) -> string()

> See external documentation.

getImage(This::wxListEvent()) -> integer()

> See external documentation.

getData(This::wxListEvent()) -> integer()

> See external documentation.

getMask(This::wxListEvent()) -> integer()

> See external documentation.

getItem(This::wxListEvent()) -> wxListItem() (see module wxListItem)

> See external documentation.

isEditCancelled(This::wxListEvent()) -> bool()

> See external documentation.

## Authors

<>