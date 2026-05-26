---
title: wxspinctrl(3) - Linux man page
source: "https://linux.die.net/man/3/wxspinctrl"
---

# wxspinctrl(3) - Linux man page

## Name

wxSpinCtrl - See external documentation: wxSpinCtrl.

## Description

See external documentation: wxSpinCtrl.

This class is derived (and can use functions) from:  
**wxControl**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxSpinCtrl()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxSpinCtrl()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow)) -> wxSpinCtrl()

> Equivalent to **new(Parent, [])** .

new(Parent::wxWindow() (see module wxWindow), Options::[Option]) -> wxSpinCtrl()

> Types:
> : 
>   Option = {id, integer()} | {value, string()} | {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()} | {min, integer()} | {max, integer()} | {initial, integer()}

> See external documentation.

create(This::wxSpinCtrl(), Parent::wxWindow() (see module wxWindow)) -> bool()

> Equivalent to **create(This, Parent, [])** .

create(This::wxSpinCtrl(), Parent::wxWindow() (see module wxWindow), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {id, integer()} | {value, string()} | {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()} | {min, integer()} | {max, integer()} | {initial, integer()}

> See external documentation.

setValue(This::wxSpinCtrl(), X::integer() | string()) -> ok

> See external documentation.  
> Alternatives:
> 
> *setValue(This::wxSpinCtrl(), Value::integer()) -> ok*
> 
> *setValue(This::wxSpinCtrl(), Text::string()) -> ok*

getValue(This::wxSpinCtrl()) -> integer()

> See external documentation.

setRange(This::wxSpinCtrl(), MinVal::integer(), MaxVal::integer()) -> ok

> See external documentation.

setSelection(This::wxSpinCtrl(), From::integer(), To::integer()) -> ok

> See external documentation.

getMin(This::wxSpinCtrl()) -> integer()

> See external documentation.

getMax(This::wxSpinCtrl()) -> integer()

> See external documentation.

destroy(This::wxSpinCtrl()) -> ok

> Destroys this object, do not use object again

## Authors

<>