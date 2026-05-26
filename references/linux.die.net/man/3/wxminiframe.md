---
title: wxminiframe(3) - Linux man page
source: "https://linux.die.net/man/3/wxminiframe"
---

# wxminiframe(3) - Linux man page

## Name

wxMiniFrame - See external documentation: wxMiniFrame.

## Description

See external documentation: wxMiniFrame.

This class is derived (and can use functions) from:  
**wxFrame**  
**wxTopLevelWindow**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxMiniFrame()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxMiniFrame()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Title::string()) -> wxMiniFrame()

> Equivalent to **new(Parent, Id, Title, [])** .

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Title::string(), Options::[Option]) -> wxMiniFrame()

> Types:
> : 
>   Option = {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()}

> See external documentation.

create(This::wxMiniFrame(), Parent::wxWindow() (see module wxWindow), Id::integer(), Title::string()) -> bool()

> Equivalent to **create(This, Parent, Id, Title, [])** .

create(This::wxMiniFrame(), Parent::wxWindow() (see module wxWindow), Id::integer(), Title::string(), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()}

> See external documentation.

destroy(This::wxMiniFrame()) -> ok

> Destroys this object, do not use object again

## Authors

<>