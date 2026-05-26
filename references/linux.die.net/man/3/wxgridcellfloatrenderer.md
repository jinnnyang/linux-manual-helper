---
title: wxgridcellfloatrenderer(3) - Linux man page
source: "https://linux.die.net/man/3/wxgridcellfloatrenderer"
---

# wxgridcellfloatrenderer(3) - Linux man page

## Name

wxGridCellFloatRenderer - See external documentation: wxGridCellFloatRenderer.

## Description

See external documentation: wxGridCellFloatRenderer.

This class is derived (and can use functions) from:  
**wxGridCellStringRenderer**  
**wxGridCellRenderer**

## Data Types

> *wxGridCellFloatRenderer()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxGridCellFloatRenderer()

> Equivalent to **new([])** .

new(Options::[Option]) -> wxGridCellFloatRenderer()

> Types:
> : 
>   Option = {width, integer()} | {precision, integer()}

> See external documentation.

getPrecision(This::wxGridCellFloatRenderer()) -> integer()

> See external documentation.

getWidth(This::wxGridCellFloatRenderer()) -> integer()

> See external documentation.

setParameters(This::wxGridCellFloatRenderer(), Params::string()) -> ok

> See external documentation.

setPrecision(This::wxGridCellFloatRenderer(), Precision::integer()) -> ok

> See external documentation.

setWidth(This::wxGridCellFloatRenderer(), Width::integer()) -> ok

> See external documentation.

destroy(This::wxGridCellFloatRenderer()) -> ok

> Destroys this object, do not use object again

## Authors

<>