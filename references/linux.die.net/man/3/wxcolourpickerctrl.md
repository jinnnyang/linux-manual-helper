---
title: wxcolourpickerctrl(3) - Linux man page
source: "https://linux.die.net/man/3/wxcolourpickerctrl"
---

# wxcolourpickerctrl(3) - Linux man page

## Name

wxColourPickerCtrl - See external documentation: wxColourPickerCtrl.

## Description

See external documentation: wxColourPickerCtrl.

This class is derived (and can use functions) from:  
**wxPickerBase**  
**wxControl**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxColourPickerCtrl()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxColourPickerCtrl()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow), Id::integer()) -> wxColourPickerCtrl()

> Equivalent to **new(Parent, Id, [])** .

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Options::[Option]) -> wxColourPickerCtrl()

> Types:
> : 
>   Option = {col, colour() (see module wx)} | {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()} | {validator, wx() (see module wx)}

> See external documentation.

create(This::wxColourPickerCtrl(), Parent::wxWindow() (see module wxWindow), Id::integer()) -> bool()

> Equivalent to **create(This, Parent, Id, [])** .

create(This::wxColourPickerCtrl(), Parent::wxWindow() (see module wxWindow), Id::integer(), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {col, colour() (see module wx)} | {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()} | {validator, wx() (see module wx)}

> See external documentation.

getColour(This::wxColourPickerCtrl()) -> colour() (see module wx)

> See external documentation.

setColour(This::wxColourPickerCtrl(), X::string() | term()) -> bool() | ok

> See external documentation.  
> Alternatives:
> 
> *setColour(This::wxColourPickerCtrl(), Text::string()) -> bool()*
> 
> *setColour(This::wxColourPickerCtrl(), Col::wx:colour()) -> ok*

destroy(This::wxColourPickerCtrl()) -> ok

> Destroys this object, do not use object again

## Authors

<>