---
title: wxfiledialog(3) - Linux man page
source: "https://linux.die.net/man/3/wxfiledialog"
---

# wxfiledialog(3) - Linux man page

## Name

wxFileDialog - See external documentation: wxFileDialog.

## Description

See external documentation: wxFileDialog.

This class is derived (and can use functions) from:  
**wxDialog**  
**wxTopLevelWindow**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxFileDialog()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new(Parent::wxWindow() (see module wxWindow)) -> wxFileDialog()

> Equivalent to **new(Parent, [])** .

new(Parent::wxWindow() (see module wxWindow), Options::[Option]) -> wxFileDialog()

> Types:
> : 
>   Option = {message, string()} | {defaultDir, string()} | {defaultFile, string()} | {wildCard, string()} | {style, integer()} | {pos, {X::integer(), Y::integer()}} | {sz, {W::integer(), H::integer()}}

> See external documentation.

getDirectory(This::wxFileDialog()) -> string()

> See external documentation.

getFilename(This::wxFileDialog()) -> string()

> See external documentation.

getFilenames(This::wxFileDialog()) -> [[string()]]

> See external documentation.

getFilterIndex(This::wxFileDialog()) -> integer()

> See external documentation.

getMessage(This::wxFileDialog()) -> string()

> See external documentation.

getPath(This::wxFileDialog()) -> string()

> See external documentation.

getPaths(This::wxFileDialog()) -> [[string()]]

> See external documentation.

getWildcard(This::wxFileDialog()) -> string()

> See external documentation.

setDirectory(This::wxFileDialog(), Dir::string()) -> ok

> See external documentation.

setFilename(This::wxFileDialog(), Name::string()) -> ok

> See external documentation.

setFilterIndex(This::wxFileDialog(), FilterIndex::integer()) -> ok

> See external documentation.

setMessage(This::wxFileDialog(), Message::string()) -> ok

> See external documentation.

setPath(This::wxFileDialog(), Path::string()) -> ok

> See external documentation.

setWildcard(This::wxFileDialog(), WildCard::string()) -> ok

> See external documentation.

destroy(This::wxFileDialog()) -> ok

> Destroys this object, do not use object again

## Authors

<>