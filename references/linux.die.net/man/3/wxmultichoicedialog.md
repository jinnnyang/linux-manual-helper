---
title: wxmultichoicedialog(3) - Linux man page
source: "https://linux.die.net/man/3/wxmultichoicedialog"
---

# wxmultichoicedialog(3) - Linux man page

## Name

wxMultiChoiceDialog - See external documentation: wxMultiChoiceDialog.

## Description

See external documentation: wxMultiChoiceDialog.

This class is derived (and can use functions) from:  
**wxDialog**  
**wxTopLevelWindow**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxMultiChoiceDialog()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxMultiChoiceDialog()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow), Message::string(), Caption::string(), Choices::[[string()]]) -> wxMultiChoiceDialog()

> Equivalent to **new(Parent, Message, Caption, Choices, [])** .

new(Parent::wxWindow() (see module wxWindow), Message::string(), Caption::string(), Choices::[[string()]], Options::[Option]) -> wxMultiChoiceDialog()

> Types:
> : 
>   Option = {style, integer()} | {pos, {X::integer(), Y::integer()}}

> See external documentation.

getSelections(This::wxMultiChoiceDialog()) -> [integer()]

> See external documentation.

setSelections(This::wxMultiChoiceDialog(), Selections::[integer()]) -> ok

> See external documentation.

destroy(This::wxMultiChoiceDialog()) -> ok

> Destroys this object, do not use object again

## Authors

<>