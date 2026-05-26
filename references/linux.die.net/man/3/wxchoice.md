---
title: wxchoice(3) - Linux man page
source: "https://linux.die.net/man/3/wxchoice"
---

# wxchoice(3) - Linux man page

## Name

wxChoice - See external documentation: wxChoice.

## Description

See external documentation: wxChoice.

This class is derived (and can use functions) from:  
**wxControlWithItems**  
**wxControl**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxChoice()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxChoice()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow), Id::integer()) -> wxChoice()

> Equivalent to **new(Parent, Id, [])** .

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Options::[Option]) -> wxChoice()

> Types:
> : 
>   Option = {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {choices, [[string()]]} | {style, integer()} | {validator, wx() (see module wx)}

> See external documentation.

create(This::wxChoice(), Parent::wxWindow() (see module wxWindow), Id::integer(), Pos::{X::integer(), Y::integer()}, Size::{W::integer(), H::integer()}, Choices::[[string()]]) -> bool()

> Equivalent to **create(This, Parent, Id, Pos, Size, Choices, [])** .

create(This::wxChoice(), Parent::wxWindow() (see module wxWindow), Id::integer(), Pos::{X::integer(), Y::integer()}, Size::{W::integer(), H::integer()}, Choices::[[string()]], Options::[Option]) -> bool()

> Types:
> : 
>   Option = {style, integer()} | {validator, wx() (see module wx)}

> See external documentation.

delete(This::wxChoice(), N::integer()) -> ok

> See external documentation.

getColumns(This::wxChoice()) -> integer()

> See external documentation.

setColumns(This::wxChoice()) -> ok

> Equivalent to **setColumns(This, [])** .

setColumns(This::wxChoice(), Options::[Option]) -> ok

> Types:
> : 
>   Option = {n, integer()}

> See external documentation.

destroy(This::wxChoice()) -> ok

> Destroys this object, do not use object again

## Authors

<>