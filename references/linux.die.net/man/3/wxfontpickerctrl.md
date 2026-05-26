---
title: wxfontpickerctrl(3) - Linux man page
source: "https://linux.die.net/man/3/wxfontpickerctrl"
---

# wxfontpickerctrl(3) - Linux man page

## Name

wxFontPickerCtrl - See external documentation: wxFontPickerCtrl.

## Description

See external documentation: wxFontPickerCtrl.

This class is derived (and can use functions) from:  
**wxPickerBase**  
**wxControl**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxFontPickerCtrl()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxFontPickerCtrl()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow), Id::integer()) -> wxFontPickerCtrl()

> Equivalent to **new(Parent, Id, [])** .

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Options::[Option]) -> wxFontPickerCtrl()

> Types:
> : 
>   Option = {initial, wxFont() (see module wxFont)} | {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()} | {validator, wx() (see module wx)}

> See external documentation.

create(This::wxFontPickerCtrl(), Parent::wxWindow() (see module wxWindow), Id::integer()) -> bool()

> Equivalent to **create(This, Parent, Id, [])** .

create(This::wxFontPickerCtrl(), Parent::wxWindow() (see module wxWindow), Id::integer(), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {initial, wxFont() (see module wxFont)} | {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()} | {validator, wx() (see module wx)}

> See external documentation.

getSelectedFont(This::wxFontPickerCtrl()) -> wxFont() (see module wxFont)

> See external documentation.

setSelectedFont(This::wxFontPickerCtrl(), F::wxFont() (see module wxFont)) -> ok

> See external documentation.

getMaxPointSize(This::wxFontPickerCtrl()) -> integer()

> See external documentation.

setMaxPointSize(This::wxFontPickerCtrl(), Max::integer()) -> ok

> See external documentation.

destroy(This::wxFontPickerCtrl()) -> ok

> Destroys this object, do not use object again

## Authors

<>