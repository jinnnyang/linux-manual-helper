---
title: wxstaticboxsizer(3) - Linux man page
source: "https://linux.die.net/man/3/wxstaticboxsizer"
---

# wxstaticboxsizer(3) - Linux man page

## Name

wxStaticBoxSizer - See external documentation: wxStaticBoxSizer.

## Description

See external documentation: wxStaticBoxSizer.

This class is derived (and can use functions) from:  
**wxBoxSizer**  
**wxSizer**

## Data Types

> *wxStaticBoxSizer()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new(X::integer() | term(), X::term() | integer()) -> wxStaticBoxSizer()

> See external documentation.  
> Alternatives:
> 
> *new(Orient::integer(), Win::wxWindow:wxWindow()) -> new(Orient,Win, [])*
> 
> *new(Box::wxStaticBox:wxStaticBox(), Orient::integer()) -> wxStaticBoxSizer()*

new(Orient::integer(), Win::wxWindow() (see module wxWindow), Options::[Option]) -> wxStaticBoxSizer()

> Types:
> : 
>   Option = {label, string()}

> See external documentation.

getStaticBox(This::wxStaticBoxSizer()) -> wxStaticBox() (see module wxStaticBox)

> See external documentation.

destroy(This::wxStaticBoxSizer()) -> ok

> Destroys this object, do not use object again

## Authors

<>