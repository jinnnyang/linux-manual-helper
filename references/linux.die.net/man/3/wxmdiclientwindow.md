---
title: wxmdiclientwindow(3) - Linux man page
source: "https://linux.die.net/man/3/wxmdiclientwindow"
---

# wxmdiclientwindow(3) - Linux man page

## Name

wxMDIClientWindow - See external documentation: wxMDIClientWindow.

## Description

See external documentation: wxMDIClientWindow.

This class is derived (and can use functions) from:  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxMDIClientWindow()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxMDIClientWindow()

> See external documentation.

new(Parent::wxMDIParentFrame() (see module wxMDIParentFrame)) -> wxMDIClientWindow()

> Equivalent to **new(Parent, [])** .

new(Parent::wxMDIParentFrame() (see module wxMDIParentFrame), Options::[Option]) -> wxMDIClientWindow()

> Types:
> : 
>   Option = {style, integer()}

> See external documentation.

createClient(This::wxMDIClientWindow(), Parent::wxMDIParentFrame() (see module wxMDIParentFrame)) -> bool()

> Equivalent to **createClient(This, Parent, [])** .

createClient(This::wxMDIClientWindow(), Parent::wxMDIParentFrame() (see module wxMDIParentFrame), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {style, integer()}

> See external documentation.

destroy(This::wxMDIClientWindow()) -> ok

> Destroys this object, do not use object again

## Authors

<>