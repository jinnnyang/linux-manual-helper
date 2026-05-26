---
title: wxtextentrydialog(3) - Linux man page
source: "https://linux.die.net/man/3/wxtextentrydialog"
---

# wxtextentrydialog(3) - Linux man page

## Name

wxTextEntryDialog - See external documentation: wxTextEntryDialog.

## Description

See external documentation: wxTextEntryDialog.

This class is derived (and can use functions) from:  
**wxDialog**  
**wxTopLevelWindow**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxTextEntryDialog()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new(Parent::wxWindow() (see module wxWindow), Message::string()) -> wxTextEntryDialog()

> Equivalent to **new(Parent, Message, [])** .

new(Parent::wxWindow() (see module wxWindow), Message::string(), Options::[Option]) -> wxTextEntryDialog()

> Types:
> : 
>   Option = {caption, string()} | {value, string()} | {style, integer()} | {pos, {X::integer(), Y::integer()}}

> See external documentation.

getValue(This::wxTextEntryDialog()) -> string()

> See external documentation.

setValue(This::wxTextEntryDialog(), Val::string()) -> ok

> See external documentation.

destroy(This::wxTextEntryDialog()) -> ok

> Destroys this object, do not use object again

## Authors

<>