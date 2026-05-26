---
title: wxdirdialog(3) - Linux man page
source: "https://linux.die.net/man/3/wxdirdialog"
---

# wxdirdialog(3) - Linux man page

## Name

wxDirDialog - See external documentation: wxDirDialog.

## Description

See external documentation: wxDirDialog.

This class is derived (and can use functions) from:  
**wxDialog**  
**wxTopLevelWindow**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxDirDialog()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new(Parent::wxWindow() (see module wxWindow)) -> wxDirDialog()

> Equivalent to **new(Parent, [])** .

new(Parent::wxWindow() (see module wxWindow), Options::[Option]) -> wxDirDialog()

> Types:
> : 
>   Option = {title, string()} | {defaultPath, string()} | {style, integer()} | {pos, {X::integer(), Y::integer()}} | {sz, {W::integer(), H::integer()}}

> See external documentation.

getPath(This::wxDirDialog()) -> string()

> See external documentation.

getMessage(This::wxDirDialog()) -> string()

> See external documentation.

setMessage(This::wxDirDialog(), Message::string()) -> ok

> See external documentation.

setPath(This::wxDirDialog(), Path::string()) -> ok

> See external documentation.

destroy(This::wxDirDialog()) -> ok

> Destroys this object, do not use object again

## Authors

<>