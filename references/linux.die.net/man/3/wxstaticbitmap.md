---
title: wxstaticbitmap(3) - Linux man page
source: "https://linux.die.net/man/3/wxstaticbitmap"
---

# wxstaticbitmap(3) - Linux man page

## Name

wxStaticBitmap - See external documentation: wxStaticBitmap.

## Description

See external documentation: wxStaticBitmap.

This class is derived (and can use functions) from:  
**wxControl**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxStaticBitmap()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxStaticBitmap()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Label::wxBitmap() (see module wxBitmap)) -> wxStaticBitmap()

> Equivalent to **new(Parent, Id, Label, [])** .

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Label::wxBitmap() (see module wxBitmap), Options::[Option]) -> wxStaticBitmap()

> Types:
> : 
>   Option = {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()}

> See external documentation.

create(This::wxStaticBitmap(), Parent::wxWindow() (see module wxWindow), Id::integer(), Label::wxBitmap() (see module wxBitmap)) -> bool()

> Equivalent to **create(This, Parent, Id, Label, [])** .

create(This::wxStaticBitmap(), Parent::wxWindow() (see module wxWindow), Id::integer(), Label::wxBitmap() (see module wxBitmap), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()}

> See external documentation.

getBitmap(This::wxStaticBitmap()) -> wxBitmap() (see module wxBitmap)

> See external documentation.

setBitmap(This::wxStaticBitmap(), Bitmap::wxBitmap() (see module wxBitmap)) -> ok

> See external documentation.

destroy(This::wxStaticBitmap()) -> ok

> Destroys this object, do not use object again

## Authors

<>