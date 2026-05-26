---
title: wxcommandevent(3) - Linux man page
source: "https://linux.die.net/man/3/wxcommandevent"
---

# wxcommandevent(3) - Linux man page

## Name

wxCommandEvent - See external documentation: wxCommandEvent.

## Description

See external documentation: wxCommandEvent.

> Use **wxEvtHandler:connect/3** with EventType::
> : *command_button_clicked* , *command_checkbox_clicked* , *command_choice_selected* , *command_listbox_selected* , *command_listbox_doubleclicked* , *command_text_updated* , *command_text_enter* , *command_menu_selected* , *command_slider_updated* , *command_radiobox_selected* , *command_radiobutton_selected* , *command_scrollbar_updated* , *command_vlbox_selected* , *command_combobox_selected* , *command_tool_rclicked* , *command_tool_enter* , *command_checklistbox_toggled* , *command_togglebutton_clicked* , *command_left_click* , *command_left_dclick* , *command_right_click* , *command_set_focus* , *command_kill_focus* ,
> 
> *command_enter*

See also the message variant **#wxCommand{** } event record type.

This class is derived (and can use functions) from:  
**wxEvent**

## Data Types

> *wxCommandEvent()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

getClientData(This::wxCommandEvent()) -> term()

> See external documentation.

getExtraLong(This::wxCommandEvent()) -> integer()

> See external documentation.

getInt(This::wxCommandEvent()) -> integer()

> See external documentation.

getSelection(This::wxCommandEvent()) -> integer()

> See external documentation.

getString(This::wxCommandEvent()) -> string()

> See external documentation.

isChecked(This::wxCommandEvent()) -> bool()

> See external documentation.

isSelection(This::wxCommandEvent()) -> bool()

> See external documentation.

setInt(This::wxCommandEvent(), I::integer()) -> ok

> See external documentation.

setString(This::wxCommandEvent(), S::string()) -> ok

> See external documentation.

## Authors

<>