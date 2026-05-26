---
title: wxstaticbox(3) - Linux man page
source: "https://linux.die.net/man/3/wxstaticbox"
---

# wxstaticbox(3) - Linux man page

## Name

wxStaticBox - See external documentation: wxStaticBox.

## Description

See external documentation: wxStaticBox.

This class is derived (and can use functions) from:  
**wxControl**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxStaticBox()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxStaticBox()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Label::string()) -> wxStaticBox()

> Equivalent to **new(Parent, Id, Label, [])** .

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Label::string(), Options::[Option]) -> wxStaticBox()

> Types:
> : 
>   Option = {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()}

> See external documentation.

create(This::wxStaticBox(), Parent::wxWindow() (see module wxWindow), Id::integer(), Label::string()) -> bool()

> Equivalent to **create(This, Parent, Id, Label, [])** .

create(This::wxStaticBox(), Parent::wxWindow() (see module wxWindow), Id::integer(), Label::string(), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()}

> See external documentation.

destroy(This::wxStaticBox()) -> ok

> Destroys this object, do not use object again

## Authors

<>