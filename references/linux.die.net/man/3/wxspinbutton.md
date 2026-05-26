---
title: wxspinbutton(3) - Linux man page
source: "https://linux.die.net/man/3/wxspinbutton"
---

# wxspinbutton(3) - Linux man page

## Name

wxSpinButton - See external documentation: wxSpinButton.

## Description

See external documentation: wxSpinButton.

This class is derived (and can use functions) from:  
**wxControl**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxSpinButton()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxSpinButton()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow)) -> wxSpinButton()

> Equivalent to **new(Parent, [])** .

new(Parent::wxWindow() (see module wxWindow), Options::[Option]) -> wxSpinButton()

> Types:
> : 
>   Option = {id, integer()} | {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()}

> See external documentation.

create(This::wxSpinButton(), Parent::wxWindow() (see module wxWindow)) -> bool()

> Equivalent to **create(This, Parent, [])** .

create(This::wxSpinButton(), Parent::wxWindow() (see module wxWindow), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {id, integer()} | {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()}

> See external documentation.

getMax(This::wxSpinButton()) -> integer()

> See external documentation.

getMin(This::wxSpinButton()) -> integer()

> See external documentation.

getValue(This::wxSpinButton()) -> integer()

> See external documentation.

setRange(This::wxSpinButton(), MinVal::integer(), MaxVal::integer()) -> ok

> See external documentation.

setValue(This::wxSpinButton(), Value::integer()) -> ok

> See external documentation.

destroy(This::wxSpinButton()) -> ok

> Destroys this object, do not use object again

## Authors

<>