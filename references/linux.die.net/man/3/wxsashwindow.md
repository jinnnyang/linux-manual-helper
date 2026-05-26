---
title: wxsashwindow(3) - Linux man page
source: "https://linux.die.net/man/3/wxsashwindow"
---

# wxsashwindow(3) - Linux man page

## Name

wxSashWindow - See external documentation: wxSashWindow.

## Description

See external documentation: wxSashWindow.

This class is derived (and can use functions) from:  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxSashWindow()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxSashWindow()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow)) -> wxSashWindow()

> Equivalent to **new(Parent, [])** .

new(Parent::wxWindow() (see module wxWindow), Options::[Option]) -> wxSashWindow()

> Types:
> : 
>   Option = {id, integer()} | {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()}

> See external documentation.

getSashVisible(This::wxSashWindow(), Edge::WxSashEdgePosition) -> bool()

> Types:
> : 
>   WxSashEdgePosition = integer()

> See external documentation.  
> WxSashEdgePosition is one of ?wxSASH_TOP | ?wxSASH_RIGHT | ?wxSASH_BOTTOM | ?wxSASH_LEFT | ?wxSASH_NONE

getMaximumSizeX(This::wxSashWindow()) -> integer()

> See external documentation.

getMaximumSizeY(This::wxSashWindow()) -> integer()

> See external documentation.

getMinimumSizeX(This::wxSashWindow()) -> integer()

> See external documentation.

getMinimumSizeY(This::wxSashWindow()) -> integer()

> See external documentation.

setMaximumSizeX(This::wxSashWindow(), Max::integer()) -> ok

> See external documentation.

setMaximumSizeY(This::wxSashWindow(), Max::integer()) -> ok

> See external documentation.

setMinimumSizeX(This::wxSashWindow(), Min::integer()) -> ok

> See external documentation.

setMinimumSizeY(This::wxSashWindow(), Min::integer()) -> ok

> See external documentation.

setSashVisible(This::wxSashWindow(), Edge::WxSashEdgePosition, Sash::bool()) -> ok

> Types:
> : 
>   WxSashEdgePosition = integer()

> See external documentation.  
> WxSashEdgePosition is one of ?wxSASH_TOP | ?wxSASH_RIGHT | ?wxSASH_BOTTOM | ?wxSASH_LEFT | ?wxSASH_NONE

destroy(This::wxSashWindow()) -> ok

> Destroys this object, do not use object again

## Authors

<>