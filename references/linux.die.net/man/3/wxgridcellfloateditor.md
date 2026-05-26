---
title: wxgridcellfloateditor(3) - Linux man page
source: "https://linux.die.net/man/3/wxgridcellfloateditor"
---

# wxgridcellfloateditor(3) - Linux man page

## Name

wxGridCellFloatEditor - See external documentation: wxGridCellFloatEditor.

## Description

See external documentation: wxGridCellFloatEditor.

This class is derived (and can use functions) from:  
**wxGridCellEditor**

## Data Types

> *wxGridCellFloatEditor()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxGridCellFloatEditor()

> Equivalent to **new([])** .

new(Options::[Option]) -> wxGridCellFloatEditor()

> Types:
> : 
>   Option = {width, integer()} | {precision, integer()}

> See external documentation.

setParameters(This::wxGridCellFloatEditor(), Params::string()) -> ok

> See external documentation.

destroy(This::wxGridCellFloatEditor()) -> ok

> Destroys this object, do not use object again

## Authors

<>