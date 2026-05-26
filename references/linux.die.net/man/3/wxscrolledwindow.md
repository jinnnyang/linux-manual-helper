---
title: wxscrolledwindow(3) - Linux man page
source: "https://linux.die.net/man/3/wxscrolledwindow"
---

# wxscrolledwindow(3) - Linux man page

## Name

wxScrolledWindow - See external documentation: wxScrolledWindow.

## Description

See external documentation: wxScrolledWindow.

This class is derived (and can use functions) from:  
**wxPanel**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxScrolledWindow()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxScrolledWindow()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow)) -> wxScrolledWindow()

> Equivalent to **new(Parent, [])** .

new(Parent::wxWindow() (see module wxWindow), Options::[Option]) -> wxScrolledWindow()

> Types:
> : 
>   Option = {winid, integer()} | {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()}

> See external documentation.

calcScrolledPosition(This::wxScrolledWindow(), Pt::{X::integer(), Y::integer()}) -> {X::integer(), Y::integer()}

> See external documentation.

calcScrolledPosition(This::wxScrolledWindow(), X::integer(), Y::integer()) -> {Xx::integer(), Yy::integer()}

> See external documentation.

calcUnscrolledPosition(This::wxScrolledWindow(), Pt::{X::integer(), Y::integer()}) -> {X::integer(), Y::integer()}

> See external documentation.

calcUnscrolledPosition(This::wxScrolledWindow(), X::integer(), Y::integer()) -> {Xx::integer(), Yy::integer()}

> See external documentation.

enableScrolling(This::wxScrolledWindow(), X_scrolling::bool(), Y_scrolling::bool()) -> ok

> See external documentation.

getScrollPixelsPerUnit(This::wxScrolledWindow()) -> {PixelsPerUnitX::integer(), PixelsPerUnitY::integer()}

> See external documentation.

getViewStart(This::wxScrolledWindow()) -> {X::integer(), Y::integer()}

> See external documentation.

doPrepareDC(This::wxScrolledWindow(), Dc::wxDC() (see module wxDC)) -> ok

> See external documentation.

prepareDC(This::wxScrolledWindow(), Dc::wxDC() (see module wxDC)) -> ok

> See external documentation.

scroll(This::wxScrolledWindow(), X::integer(), Y::integer()) -> ok

> See external documentation.

setScrollbars(This::wxScrolledWindow(), PixelsPerUnitX::integer(), PixelsPerUnitY::integer(), NoUnitsX::integer(), NoUnitsY::integer()) -> ok

> Equivalent to **setScrollbars(This, PixelsPerUnitX, PixelsPerUnitY, NoUnitsX, NoUnitsY, [])** .

setScrollbars(This::wxScrolledWindow(), PixelsPerUnitX::integer(), PixelsPerUnitY::integer(), NoUnitsX::integer(), NoUnitsY::integer(), Options::[Option]) -> ok

> Types:
> : 
>   Option = {xPos, integer()} | {yPos, integer()} | {noRefresh, bool()}

> See external documentation.

setScrollRate(This::wxScrolledWindow(), Xstep::integer(), Ystep::integer()) -> ok

> See external documentation.

setTargetWindow(This::wxScrolledWindow(), Target::wxWindow() (see module wxWindow)) -> ok

> See external documentation.

destroy(This::wxScrolledWindow()) -> ok

> Destroys this object, do not use object again

## Authors

<>