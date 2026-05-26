---
title: wxfiledirpickerevent(3) - Linux man page
source: "https://linux.die.net/man/3/wxfiledirpickerevent"
---

# wxfiledirpickerevent(3) - Linux man page

## Name

wxFileDirPickerEvent - See external documentation: wxFileDirPickerEvent.

## Description

See external documentation: wxFileDirPickerEvent.

> Use **wxEvtHandler:connect/3** with EventType::
> : *command_filepicker_changed* ,
> 
> *command_dirpicker_changed*

See also the message variant **#wxFileDirPicker{** } event record type.

This class is derived (and can use functions) from:  
**wxCommandEvent**  
**wxEvent**

## Data Types

> *wxFileDirPickerEvent()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

getPath(This::wxFileDirPickerEvent()) -> string()

> See external documentation.

## Authors

<>