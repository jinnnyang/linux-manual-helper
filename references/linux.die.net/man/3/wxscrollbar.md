---
title: wxscrollbar(3) - Linux man page
source: "https://linux.die.net/man/3/wxscrollbar"
---

# wxscrollbar(3) - Linux man page

## Name

wxScrollBar - See external documentation: wxScrollBar.

## Description

See external documentation: wxScrollBar.

This class is derived (and can use functions) from:  
**wxControl**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxScrollBar()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxScrollBar()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow), Id::integer()) -> wxScrollBar()

> Equivalent to **new(Parent, Id, [])** .

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Options::[Option]) -> wxScrollBar()

> Types:
> : 
>   Option = {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()} | {validator, wx() (see module wx)}

> See external documentation.

create(This::wxScrollBar(), Parent::wxWindow() (see module wxWindow), Id::integer()) -> bool()

> Equivalent to **create(This, Parent, Id, [])** .

create(This::wxScrollBar(), Parent::wxWindow() (see module wxWindow), Id::integer(), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()} | {validator, wx() (see module wx)}

> See external documentation.

getRange(This::wxScrollBar()) -> integer()

> See external documentation.

getPageSize(This::wxScrollBar()) -> integer()

> See external documentation.

getThumbPosition(This::wxScrollBar()) -> integer()

> See external documentation.

getThumbSize(This::wxScrollBar()) -> integer()

> See external documentation.

setThumbPosition(This::wxScrollBar(), ViewStart::integer()) -> ok

> See external documentation.

setScrollbar(This::wxScrollBar(), Position::integer(), ThumbSize::integer(), Range::integer(), PageSize::integer()) -> ok

> Equivalent to **setScrollbar(This, Position, ThumbSize, Range, PageSize, [])** .

setScrollbar(This::wxScrollBar(), Position::integer(), ThumbSize::integer(), Range::integer(), PageSize::integer(), Options::[Option]) -> ok

> Types:
> : 
>   Option = {refresh, bool()}

> See external documentation.

destroy(This::wxScrollBar()) -> ok

> Destroys this object, do not use object again

## Authors

<>