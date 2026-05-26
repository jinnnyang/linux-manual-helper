---
title: wxcolourdialog(3) - Linux man page
source: "https://linux.die.net/man/3/wxcolourdialog"
---

# wxcolourdialog(3) - Linux man page

## Name

wxColourDialog - See external documentation: wxColourDialog.

## Description

See external documentation: wxColourDialog.

This class is derived (and can use functions) from:  
**wxDialog**  
**wxTopLevelWindow**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxColourDialog()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxColourDialog()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow)) -> wxColourDialog()

> Equivalent to **new(Parent, [])** .

new(Parent::wxWindow() (see module wxWindow), Options::[Option]) -> wxColourDialog()

> Types:
> : 
>   Option = {data, wxColourData() (see module wxColourData)}

> See external documentation.

create(This::wxColourDialog(), Parent::wxWindow() (see module wxWindow)) -> bool()

> Equivalent to **create(This, Parent, [])** .

create(This::wxColourDialog(), Parent::wxWindow() (see module wxWindow), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {data, wxColourData() (see module wxColourData)}

> See external documentation.

getColourData(This::wxColourDialog()) -> wxColourData() (see module wxColourData)

> See external documentation.

destroy(This::wxColourDialog()) -> ok

> Destroys this object, do not use object again

## Authors

<>