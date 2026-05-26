---
title: wxmdiparentframe(3) - Linux man page
source: "https://linux.die.net/man/3/wxmdiparentframe"
---

# wxmdiparentframe(3) - Linux man page

## Name

wxMDIParentFrame - See external documentation: wxMDIParentFrame.

## Description

See external documentation: wxMDIParentFrame.

This class is derived (and can use functions) from:  
**wxFrame**  
**wxTopLevelWindow**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxMDIParentFrame()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxMDIParentFrame()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Title::string()) -> wxMDIParentFrame()

> Equivalent to **new(Parent, Id, Title, [])** .

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Title::string(), Options::[Option]) -> wxMDIParentFrame()

> Types:
> : 
>   Option = {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()}

> See external documentation.

activateNext(This::wxMDIParentFrame()) -> ok

> See external documentation.

activatePrevious(This::wxMDIParentFrame()) -> ok

> See external documentation.

arrangeIcons(This::wxMDIParentFrame()) -> ok

> See external documentation.

cascade(This::wxMDIParentFrame()) -> ok

> See external documentation.

create(This::wxMDIParentFrame(), Parent::wxWindow() (see module wxWindow), Id::integer(), Title::string()) -> bool()

> Equivalent to **create(This, Parent, Id, Title, [])** .

create(This::wxMDIParentFrame(), Parent::wxWindow() (see module wxWindow), Id::integer(), Title::string(), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()}

> See external documentation.

getActiveChild(This::wxMDIParentFrame()) -> wxMDIChildFrame() (see module wxMDIChildFrame)

> See external documentation.

getClientWindow(This::wxMDIParentFrame()) -> wxMDIClientWindow() (see module wxMDIClientWindow)

> See external documentation.

tile(This::wxMDIParentFrame()) -> ok

> Equivalent to **tile(This, [])** .

tile(This::wxMDIParentFrame(), Options::[Option]) -> ok

> Types:
> : 
>   Option = {orient, WxOrientation}  
>   WxOrientation = integer()

> See external documentation.  
> WxOrientation is one of ?wxHORIZONTAL | ?wxVERTICAL | ?wxBOTH

destroy(This::wxMDIParentFrame()) -> ok

> Destroys this object, do not use object again

## Authors

<>