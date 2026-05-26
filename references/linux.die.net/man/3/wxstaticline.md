---
title: wxstaticline(3) - Linux man page
source: "https://linux.die.net/man/3/wxstaticline"
---

# wxstaticline(3) - Linux man page

## Name

wxStaticLine - See external documentation: wxStaticLine.

## Description

See external documentation: wxStaticLine.

This class is derived (and can use functions) from:  
**wxControl**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxStaticLine()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxStaticLine()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow)) -> wxStaticLine()

> Equivalent to **new(Parent, [])** .

new(Parent::wxWindow() (see module wxWindow), Options::[Option]) -> wxStaticLine()

> Types:
> : 
>   Option = {id, integer()} | {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()}

> See external documentation.

create(This::wxStaticLine(), Parent::wxWindow() (see module wxWindow)) -> bool()

> Equivalent to **create(This, Parent, [])** .

create(This::wxStaticLine(), Parent::wxWindow() (see module wxWindow), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {id, integer()} | {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()}

> See external documentation.

isVertical(This::wxStaticLine()) -> bool()

> See external documentation.

getDefaultSize() -> integer()

> See external documentation.

destroy(This::wxStaticLine()) -> ok

> Destroys this object, do not use object again

## Authors

<>