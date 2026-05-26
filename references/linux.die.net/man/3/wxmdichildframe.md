---
title: wxmdichildframe(3) - Linux man page
source: "https://linux.die.net/man/3/wxmdichildframe"
---

# wxmdichildframe(3) - Linux man page

## Name

wxMDIChildFrame - See external documentation: wxMDIChildFrame.

## Description

See external documentation: wxMDIChildFrame.

This class is derived (and can use functions) from:  
**wxFrame**  
**wxTopLevelWindow**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxMDIChildFrame()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxMDIChildFrame()

> See external documentation.

new(Parent::wxMDIParentFrame() (see module wxMDIParentFrame), Id::integer(), Title::string()) -> wxMDIChildFrame()

> Equivalent to **new(Parent, Id, Title, [])** .

new(Parent::wxMDIParentFrame() (see module wxMDIParentFrame), Id::integer(), Title::string(), Options::[Option]) -> wxMDIChildFrame()

> Types:
> : 
>   Option = {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()}

> See external documentation.

activate(This::wxMDIChildFrame()) -> ok

> See external documentation.

create(This::wxMDIChildFrame(), Parent::wxMDIParentFrame() (see module wxMDIParentFrame), Id::integer(), Title::string()) -> bool()

> Equivalent to **create(This, Parent, Id, Title, [])** .

create(This::wxMDIChildFrame(), Parent::wxMDIParentFrame() (see module wxMDIParentFrame), Id::integer(), Title::string(), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()}

> See external documentation.

maximize(This::wxMDIChildFrame()) -> ok

> Equivalent to **maximize(This, [])** .

maximize(This::wxMDIChildFrame(), Options::[Option]) -> ok

> Types:
> : 
>   Option = {maximize, bool()}

> See external documentation.

restore(This::wxMDIChildFrame()) -> ok

> See external documentation.

destroy(This::wxMDIChildFrame()) -> ok

> Destroys this object, do not use object again

## Authors

<>