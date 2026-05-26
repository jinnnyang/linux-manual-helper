---
title: "wxcaret(3): See external documentation: wxCaret - Linux man page"
source: "https://linux.die.net/man/3/wxcaret"
---

# wxcaret(3) - Linux man page

## Name

wxCaret - See external documentation: wxCaret.

## Description

See external documentation: wxCaret.

## Data Types

> *wxCaret()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new(Window::wxWindow() (see module wxWindow), Size::{W::integer(), H::integer()}) -> wxCaret()

> See external documentation.

new(Window::wxWindow() (see module wxWindow), Width::integer(), Height::integer()) -> wxCaret()

> See external documentation.

create(This::wxCaret(), Window::wxWindow() (see module wxWindow), Size::{W::integer(), H::integer()}) -> bool()

> See external documentation.

create(This::wxCaret(), Window::wxWindow() (see module wxWindow), Width::integer(), Height::integer()) -> bool()

> See external documentation.

getBlinkTime() -> integer()

> See external documentation.

getPosition(This::wxCaret()) -> {X::integer(), Y::integer()}

> See external documentation.

getSize(This::wxCaret()) -> {W::integer(), H::integer()}

> See external documentation.

getWindow(This::wxCaret()) -> wxWindow() (see module wxWindow)

> See external documentation.

hide(This::wxCaret()) -> ok

> See external documentation.

isOk(This::wxCaret()) -> bool()

> See external documentation.

isVisible(This::wxCaret()) -> bool()

> See external documentation.

move(This::wxCaret(), Pt::{X::integer(), Y::integer()}) -> ok

> See external documentation.

move(This::wxCaret(), X::integer(), Y::integer()) -> ok

> See external documentation.

setBlinkTime(Milliseconds::integer()) -> ok

> See external documentation.

setSize(This::wxCaret(), Size::{W::integer(), H::integer()}) -> ok

> See external documentation.

setSize(This::wxCaret(), Width::integer(), Height::integer()) -> ok

> See external documentation.

show(This::wxCaret()) -> ok

> Equivalent to **show(This, [])** .

show(This::wxCaret(), Options::[Option]) -> ok

> Types:
> : 
>   Option = {show, bool()}

> See external documentation.

destroy(This::wxCaret()) -> ok

> Destroys this object, do not use object again

## Authors

<>