---
title: wxsizeritem(3) - Linux man page
source: "https://linux.die.net/man/3/wxsizeritem"
---

# wxsizeritem(3) - Linux man page

## Name

wxSizerItem - See external documentation: wxSizerItem.

## Description

See external documentation: wxSizerItem.

## Data Types

> *wxSizerItem()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxSizerItem()

> See external documentation.

new(Window::wxWindow() (see module wxWindow) | wxSizer() (see module wxSizer), Flags::wxSizerFlags() (see module wxSizerFlags)) -> wxSizerItem()

> See external documentation.

new(Width::integer(), Height::integer(), Flags::wxSizerFlags() (see module wxSizerFlags)) -> wxSizerItem()

> See external documentation.

new(Window::wxWindow() (see module wxWindow) | wxSizer() (see module wxSizer), Proportion::integer(), Flag::integer(), Border::integer(), UserData::wx() (see module wx)) -> wxSizerItem()

> See external documentation.

new(Width::integer(), Height::integer(), Proportion::integer(), Flag::integer(), Border::integer(), UserData::wx() (see module wx)) -> wxSizerItem()

> See external documentation.

calcMin(This::wxSizerItem()) -> {W::integer(), H::integer()}

> See external documentation.

deleteWindows(This::wxSizerItem()) -> ok

> See external documentation.

detachSizer(This::wxSizerItem()) -> ok

> See external documentation.

getBorder(This::wxSizerItem()) -> integer()

> See external documentation.

getFlag(This::wxSizerItem()) -> integer()

> See external documentation.

getMinSize(This::wxSizerItem()) -> {W::integer(), H::integer()}

> See external documentation.

getPosition(This::wxSizerItem()) -> {X::integer(), Y::integer()}

> See external documentation.

getProportion(This::wxSizerItem()) -> integer()

> See external documentation.

getRatio(This::wxSizerItem()) -> float()

> See external documentation.

getRect(This::wxSizerItem()) -> {X::integer(), Y::integer(), W::integer(), H::integer()}

> See external documentation.

getSize(This::wxSizerItem()) -> {W::integer(), H::integer()}

> See external documentation.

getSizer(This::wxSizerItem()) -> wxSizer() (see module wxSizer)

> See external documentation.

getSpacer(This::wxSizerItem()) -> {W::integer(), H::integer()}

> See external documentation.

getUserData(This::wxSizerItem()) -> wx() (see module wx)

> See external documentation.

getWindow(This::wxSizerItem()) -> wxWindow() (see module wxWindow)

> See external documentation.

isSizer(This::wxSizerItem()) -> bool()

> See external documentation.

isShown(This::wxSizerItem()) -> bool()

> See external documentation.

isSpacer(This::wxSizerItem()) -> bool()

> See external documentation.

isWindow(This::wxSizerItem()) -> bool()

> See external documentation.

setBorder(This::wxSizerItem(), Border::integer()) -> ok

> See external documentation.

setDimension(This::wxSizerItem(), Pos::{X::integer(), Y::integer()}, Size::{W::integer(), H::integer()}) -> ok

> See external documentation.

setFlag(This::wxSizerItem(), Flag::integer()) -> ok

> See external documentation.

setInitSize(This::wxSizerItem(), X::integer(), Y::integer()) -> ok

> See external documentation.

setMinSize(This::wxSizerItem(), Size::{W::integer(), H::integer()}) -> ok

> See external documentation.

setMinSize(This::wxSizerItem(), X::integer(), Y::integer()) -> ok

> See external documentation.

setProportion(This::wxSizerItem(), Proportion::integer()) -> ok

> See external documentation.

setRatio(This::wxSizerItem(), X::float() | term()) -> ok

> See external documentation.  
> Alternatives:
> 
> *setRatio(This::wxSizerItem(), Ratio::float()) -> ok*
> 
> *setRatio(This::wxSizerItem(), Size::{W::integer(),H::integer()}) -> ok*

setRatio(This::wxSizerItem(), Width::integer(), Height::integer()) -> ok

> See external documentation.

setSizer(This::wxSizerItem(), Sizer::wxSizer() (see module wxSizer)) -> ok

> See external documentation.

setSpacer(This::wxSizerItem(), Size::{W::integer(), H::integer()}) -> ok

> See external documentation.

setSpacer(This::wxSizerItem(), Width::integer(), Height::integer()) -> ok

> See external documentation.

setWindow(This::wxSizerItem(), Window::wxWindow() (see module wxWindow)) -> ok

> See external documentation.

show(This::wxSizerItem(), Show::bool()) -> ok

> See external documentation.

destroy(This::wxSizerItem()) -> ok

> Destroys this object, do not use object again

## Authors

<>