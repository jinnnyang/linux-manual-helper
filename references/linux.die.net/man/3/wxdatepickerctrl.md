---
title: wxdatepickerctrl(3) - Linux man page
source: "https://linux.die.net/man/3/wxdatepickerctrl"
---

# wxdatepickerctrl(3) - Linux man page

## Name

wxDatePickerCtrl - See external documentation: wxDatePickerCtrl.

## Description

See external documentation: wxDatePickerCtrl.

This class is derived (and can use functions) from:  
**wxPickerBase**  
**wxControl**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxDatePickerCtrl()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxDatePickerCtrl()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow), Id::integer()) -> wxDatePickerCtrl()

> Equivalent to **new(Parent, Id, [])** .

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Options::[Option]) -> wxDatePickerCtrl()

> Types:
> : 
>   Option = {date, datetime() (see module wx)} | {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()} | {validator, wx() (see module wx)}

> See external documentation.

getRange(This::wxDatePickerCtrl(), Dt1::datetime() (see module wx), Dt2::datetime() (see module wx)) -> bool()

> See external documentation.

getValue(This::wxDatePickerCtrl()) -> datetime() (see module wx)

> See external documentation.

setRange(This::wxDatePickerCtrl(), Dt1::datetime() (see module wx), Dt2::datetime() (see module wx)) -> ok

> See external documentation.

setValue(This::wxDatePickerCtrl(), Date::datetime() (see module wx)) -> ok

> See external documentation.

destroy(This::wxDatePickerCtrl()) -> ok

> Destroys this object, do not use object again

## Authors

<>