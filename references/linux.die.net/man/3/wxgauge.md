---
title: "wxgauge(3): See external documentation: wxGauge - Linux man page"
source: "https://linux.die.net/man/3/wxgauge"
---

# wxgauge(3) - Linux man page

## Name

wxGauge - See external documentation: wxGauge.

## Description

See external documentation: wxGauge.

This class is derived (and can use functions) from:  
**wxControl**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxGauge()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxGauge()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Range::integer()) -> wxGauge()

> Equivalent to **new(Parent, Id, Range, [])** .

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Range::integer(), Options::[Option]) -> wxGauge()

> Types:
> : 
>   Option = {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()} | {validator, wx() (see module wx)}

> See external documentation.

create(This::wxGauge(), Parent::wxWindow() (see module wxWindow), Id::integer(), Range::integer()) -> bool()

> Equivalent to **create(This, Parent, Id, Range, [])** .

create(This::wxGauge(), Parent::wxWindow() (see module wxWindow), Id::integer(), Range::integer(), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()} | {validator, wx() (see module wx)}

> See external documentation.

getBezelFace(This::wxGauge()) -> integer()

> See external documentation.

getRange(This::wxGauge()) -> integer()

> See external documentation.

getShadowWidth(This::wxGauge()) -> integer()

> See external documentation.

getValue(This::wxGauge()) -> integer()

> See external documentation.

isVertical(This::wxGauge()) -> bool()

> See external documentation.

setBezelFace(This::wxGauge(), W::integer()) -> ok

> See external documentation.

setRange(This::wxGauge(), R::integer()) -> ok

> See external documentation.

setShadowWidth(This::wxGauge(), W::integer()) -> ok

> See external documentation.

setValue(This::wxGauge(), Pos::integer()) -> ok

> See external documentation.

pulse(This::wxGauge()) -> ok

> See external documentation.

destroy(This::wxGauge()) -> ok

> Destroys this object, do not use object again

## Authors

<>