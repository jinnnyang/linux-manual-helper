---
title: wxsinglechoicedialog(3) - Linux man page
source: "https://linux.die.net/man/3/wxsinglechoicedialog"
---

# wxsinglechoicedialog(3) - Linux man page

## Name

wxSingleChoiceDialog - See external documentation: wxSingleChoiceDialog.

## Description

See external documentation: wxSingleChoiceDialog.

This class is derived (and can use functions) from:  
**wxDialog**  
**wxTopLevelWindow**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxSingleChoiceDialog()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxSingleChoiceDialog()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow), Message::string(), Caption::string(), Choices::[[string()]]) -> wxSingleChoiceDialog()

> Equivalent to **new(Parent, Message, Caption, Choices, [])** .

new(Parent::wxWindow() (see module wxWindow), Message::string(), Caption::string(), Choices::[[string()]], Options::[Option]) -> wxSingleChoiceDialog()

> Types:
> : 
>   Option = {style, integer()} | {pos, {X::integer(), Y::integer()}}

> See external documentation.

getSelection(This::wxSingleChoiceDialog()) -> integer()

> See external documentation.

getStringSelection(This::wxSingleChoiceDialog()) -> string()

> See external documentation.

setSelection(This::wxSingleChoiceDialog(), Sel::integer()) -> ok

> See external documentation.

destroy(This::wxSingleChoiceDialog()) -> ok

> Destroys this object, do not use object again

## Authors

<>