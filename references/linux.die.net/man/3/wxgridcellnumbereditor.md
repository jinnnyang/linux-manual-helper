---
title: wxgridcellnumbereditor(3) - Linux man page
source: "https://linux.die.net/man/3/wxgridcellnumbereditor"
---

# wxgridcellnumbereditor(3) - Linux man page

## Name

wxGridCellNumberEditor - See external documentation: wxGridCellNumberEditor.

## Description

See external documentation: wxGridCellNumberEditor.

This class is derived (and can use functions) from:  
**wxGridCellTextEditor**  
**wxGridCellEditor**

## Data Types

> *wxGridCellNumberEditor()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxGridCellNumberEditor()

> Equivalent to **new([])** .

new(Options::[Option]) -> wxGridCellNumberEditor()

> Types:
> : 
>   Option = {min, integer()} | {max, integer()}

> See external documentation.

getValue(This::wxGridCellNumberEditor()) -> string()

> See external documentation.

setParameters(This::wxGridCellNumberEditor(), Params::string()) -> ok

> See external documentation.

destroy(This::wxGridCellNumberEditor()) -> ok

> Destroys this object, do not use object again

## Authors

<>