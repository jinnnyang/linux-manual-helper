---
title: wxgenericdirctrl(3) - Linux man page
source: "https://linux.die.net/man/3/wxgenericdirctrl"
---

# wxgenericdirctrl(3) - Linux man page

## Name

wxGenericDirCtrl - See external documentation: wxGenericDirCtrl.

## Description

See external documentation: wxGenericDirCtrl.

This class is derived (and can use functions) from:  
**wxControl**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxGenericDirCtrl()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxGenericDirCtrl()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow)) -> wxGenericDirCtrl()

> Equivalent to **new(Parent, [])** .

new(Parent::wxWindow() (see module wxWindow), Options::[Option]) -> wxGenericDirCtrl()

> Types:
> : 
>   Option = {id, integer()} | {dir, string()} | {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()} | {filter, string()} | {defaultFilter, integer()}

> See external documentation.

create(This::wxGenericDirCtrl(), Parent::wxWindow() (see module wxWindow)) -> bool()

> Equivalent to **create(This, Parent, [])** .

create(This::wxGenericDirCtrl(), Parent::wxWindow() (see module wxWindow), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {id, integer()} | {dir, string()} | {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()} | {filter, string()} | {defaultFilter, integer()}

> See external documentation.

init(This::wxGenericDirCtrl()) -> ok

> See external documentation.

collapseTree(This::wxGenericDirCtrl()) -> ok

> See external documentation.

expandPath(This::wxGenericDirCtrl(), Path::string()) -> bool()

> See external documentation.

getDefaultPath(This::wxGenericDirCtrl()) -> string()

> See external documentation.

getPath(This::wxGenericDirCtrl()) -> string()

> See external documentation.

getFilePath(This::wxGenericDirCtrl()) -> string()

> See external documentation.

getFilter(This::wxGenericDirCtrl()) -> string()

> See external documentation.

getFilterIndex(This::wxGenericDirCtrl()) -> integer()

> See external documentation.

getRootId(This::wxGenericDirCtrl()) -> integer()

> See external documentation.

getTreeCtrl(This::wxGenericDirCtrl()) -> wxTreeCtrl() (see module wxTreeCtrl)

> See external documentation.

reCreateTree(This::wxGenericDirCtrl()) -> ok

> See external documentation.

setDefaultPath(This::wxGenericDirCtrl(), Path::string()) -> ok

> See external documentation.

setFilter(This::wxGenericDirCtrl(), Filter::string()) -> ok

> See external documentation.

setFilterIndex(This::wxGenericDirCtrl(), N::integer()) -> ok

> See external documentation.

setPath(This::wxGenericDirCtrl(), Path::string()) -> ok

> See external documentation.

destroy(This::wxGenericDirCtrl()) -> ok

> Destroys this object, do not use object again

## Authors

<>