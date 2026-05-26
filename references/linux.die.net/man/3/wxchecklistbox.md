---
title: wxchecklistbox(3) - Linux man page
source: "https://linux.die.net/man/3/wxchecklistbox"
---

# wxchecklistbox(3) - Linux man page

## Name

wxCheckListBox - See external documentation: wxCheckListBox.

## Description

See external documentation: wxCheckListBox.

This class is derived (and can use functions) from:  
**wxListBox**  
**wxControlWithItems**  
**wxControl**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxCheckListBox()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxCheckListBox()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow), Id::integer()) -> wxCheckListBox()

> Equivalent to **new(Parent, Id, [])** .

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Options::[Option]) -> wxCheckListBox()

> Types:
> : 
>   Option = {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {choices, [[string()]]} | {style, integer()} | {validator, wx() (see module wx)}

> See external documentation.

check(This::wxCheckListBox(), Index::integer()) -> ok

> Equivalent to **check(This, Index, [])** .

check(This::wxCheckListBox(), Index::integer(), Options::[Option]) -> ok

> Types:
> : 
>   Option = {check, bool()}

> See external documentation.

isChecked(This::wxCheckListBox(), Index::integer()) -> bool()

> See external documentation.

destroy(This::wxCheckListBox()) -> ok

> Destroys this object, do not use object again

## Authors

<>