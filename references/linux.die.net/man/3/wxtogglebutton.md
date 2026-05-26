---
title: wxtogglebutton(3) - Linux man page
source: "https://linux.die.net/man/3/wxtogglebutton"
---

# wxtogglebutton(3) - Linux man page

## Name

wxToggleButton - See external documentation: wxToggleButton.

## Description

See external documentation: wxToggleButton.

This class is derived (and can use functions) from:  
**wxControl**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxToggleButton()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxToggleButton()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Label::string()) -> wxToggleButton()

> Equivalent to **new(Parent, Id, Label, [])** .

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Label::string(), Options::[Option]) -> wxToggleButton()

> Types:
> : 
>   Option = {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()} | {validator, wx() (see module wx)}

> See external documentation.

create(This::wxToggleButton(), Parent::wxWindow() (see module wxWindow), Id::integer(), Label::string()) -> bool()

> Equivalent to **create(This, Parent, Id, Label, [])** .

create(This::wxToggleButton(), Parent::wxWindow() (see module wxWindow), Id::integer(), Label::string(), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()} | {validator, wx() (see module wx)}

> See external documentation.

getValue(This::wxToggleButton()) -> bool()

> See external documentation.

setValue(This::wxToggleButton(), State::bool()) -> ok

> See external documentation.

destroy(This::wxToggleButton()) -> ok

> Destroys this object, do not use object again

## Authors

<>