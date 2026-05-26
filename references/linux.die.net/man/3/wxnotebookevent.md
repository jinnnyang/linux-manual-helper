---
title: wxnotebookevent(3) - Linux man page
source: "https://linux.die.net/man/3/wxnotebookevent"
---

# wxnotebookevent(3) - Linux man page

## Name

wxNotebookEvent - See external documentation: wxNotebookEvent.

## Description

See external documentation: wxNotebookEvent.

> Use **wxEvtHandler:connect/3** with EventType::
> : *command_notebook_page_changed* ,
> 
> *command_notebook_page_changing*

See also the message variant **#wxNotebook{** } event record type.

This class is derived (and can use functions) from:  
**wxNotifyEvent**  
**wxCommandEvent**  
**wxEvent**

## Data Types

> *wxNotebookEvent()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

getOldSelection(This::wxNotebookEvent()) -> integer()

> See external documentation.

getSelection(This::wxNotebookEvent()) -> integer()

> See external documentation.

setOldSelection(This::wxNotebookEvent(), NOldSel::integer()) -> ok

> See external documentation.

setSelection(This::wxNotebookEvent(), NSel::integer()) -> ok

> See external documentation.

## Authors

<>