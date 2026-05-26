---
title: wxiconbundle(3) - Linux man page
source: "https://linux.die.net/man/3/wxiconbundle"
---

# wxiconbundle(3) - Linux man page

## Name

wxIconBundle - See external documentation: wxIconBundle.

## Description

See external documentation: wxIconBundle.

## Data Types

> *wxIconBundle()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxIconBundle()

> See external documentation.

new(Ic::wxIconBundle() | wxIcon() (see module wxIcon)) -> wxIconBundle()

> See external documentation.

new(File::string(), Type::integer()) -> wxIconBundle()

> See external documentation.

addIcon(This::wxIconBundle(), Icon::wxIcon() (see module wxIcon)) -> ok

> See external documentation.

addIcon(This::wxIconBundle(), File::string(), Type::integer()) -> ok

> See external documentation.

getIcon(This::wxIconBundle()) -> wxIcon() (see module wxIcon)

> Equivalent to **getIcon(This, [])** .

getIcon(This::wxIconBundle(), X::term()) -> wxIcon() (see module wxIcon)

> See external documentation.  
> Alternatives:
> 
> *getIcon(This::wxIconBundle(), [Option]) -> wxIcon:wxIcon()*  
> Option = {size, integer()}
> 
> *getIcon(This::wxIconBundle(), Size::{W::integer(),H::integer()}) -> wxIcon:wxIcon()*

destroy(This::wxIconBundle()) -> ok

> Destroys this object, do not use object again

## Authors

<>