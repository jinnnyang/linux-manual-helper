---
title: wxmessagedialog(3) - Linux man page
source: "https://linux.die.net/man/3/wxmessagedialog"
---

# wxmessagedialog(3) - Linux man page

## Name

wxMessageDialog - See external documentation: wxMessageDialog.

## Description

See external documentation: wxMessageDialog.

This class is derived (and can use functions) from:  
**wxDialog**  
**wxTopLevelWindow**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxMessageDialog()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new(Parent::wxWindow() (see module wxWindow), Message::string()) -> wxMessageDialog()

> Equivalent to **new(Parent, Message, [])** .

new(Parent::wxWindow() (see module wxWindow), Message::string(), Options::[Option]) -> wxMessageDialog()

> Types:
> : 
>   Option = {caption, string()} | {style, integer()} | {pos, {X::integer(), Y::integer()}}

> See external documentation.

destroy(This::wxMessageDialog()) -> ok

> Destroys this object, do not use object again

## Authors

<>