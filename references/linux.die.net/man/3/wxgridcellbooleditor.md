---
title: wxgridcellbooleditor(3) - Linux man page
source: "https://linux.die.net/man/3/wxgridcellbooleditor"
---

# wxgridcellbooleditor(3) - Linux man page

## Name

wxGridCellBoolEditor - See external documentation: wxGridCellBoolEditor.

## Description

See external documentation: wxGridCellBoolEditor.

This class is derived (and can use functions) from:  
**wxGridCellEditor**

## Data Types

> *wxGridCellBoolEditor()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxGridCellBoolEditor()

> See external documentation.

isTrueValue(Value::string()) -> bool()

> See external documentation.

useStringValues() -> ok

> Equivalent to **useStringValues([])** .

useStringValues(Options::[Option]) -> ok

> Types:
> : 
>   Option = {valueTrue, string()} | {valueFalse, string()}

> See external documentation.

destroy(This::wxGridCellBoolEditor()) -> ok

> Destroys this object, do not use object again

## Authors

<>