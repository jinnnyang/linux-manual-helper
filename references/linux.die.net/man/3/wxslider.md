---
title: wxslider(3) - Linux man page
source: "https://linux.die.net/man/3/wxslider"
---

# wxslider(3) - Linux man page

## Name

wxSlider - See external documentation: wxSlider.

## Description

See external documentation: wxSlider.

This class is derived (and can use functions) from:  
**wxControl**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxSlider()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxSlider()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Value::integer(), MinValue::integer(), MaxValue::integer()) -> wxSlider()

> Equivalent to **new(Parent, Id, Value, MinValue, MaxValue, [])** .

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Value::integer(), MinValue::integer(), MaxValue::integer(), Options::[Option]) -> wxSlider()

> Types:
> : 
>   Option = {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()} | {validator, wx() (see module wx)}

> See external documentation.

create(This::wxSlider(), Parent::wxWindow() (see module wxWindow), Id::integer(), Value::integer(), MinValue::integer(), MaxValue::integer()) -> bool()

> Equivalent to **create(This, Parent, Id, Value, MinValue, MaxValue, [])** .

create(This::wxSlider(), Parent::wxWindow() (see module wxWindow), Id::integer(), Value::integer(), MinValue::integer(), MaxValue::integer(), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()} | {validator, wx() (see module wx)}

> See external documentation.

getLineSize(This::wxSlider()) -> integer()

> See external documentation.

getMax(This::wxSlider()) -> integer()

> See external documentation.

getMin(This::wxSlider()) -> integer()

> See external documentation.

getPageSize(This::wxSlider()) -> integer()

> See external documentation.

getThumbLength(This::wxSlider()) -> integer()

> See external documentation.

getValue(This::wxSlider()) -> integer()

> See external documentation.

setLineSize(This::wxSlider(), LineSize::integer()) -> ok

> See external documentation.

setPageSize(This::wxSlider(), PageSize::integer()) -> ok

> See external documentation.

setRange(This::wxSlider(), MinValue::integer(), MaxValue::integer()) -> ok

> See external documentation.

setThumbLength(This::wxSlider(), LenPixels::integer()) -> ok

> See external documentation.

setValue(This::wxSlider(), Value::integer()) -> ok

> See external documentation.

destroy(This::wxSlider()) -> ok

> Destroys this object, do not use object again

## Authors

<>