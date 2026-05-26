---
title: wxflexgridsizer(3) - Linux man page
source: "https://linux.die.net/man/3/wxflexgridsizer"
---

# wxflexgridsizer(3) - Linux man page

## Name

wxFlexGridSizer - See external documentation: wxFlexGridSizer.

## Description

See external documentation: wxFlexGridSizer.

This class is derived (and can use functions) from:  
**wxGridSizer**  
**wxSizer**

## Data Types

> *wxFlexGridSizer()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new(Cols::integer()) -> wxFlexGridSizer()

> Equivalent to **new(Cols, [])** .

new(Cols::integer(), Options::[Option]) -> wxFlexGridSizer()

> Types:
> : 
>   Option = {vgap, integer()} | {hgap, integer()}

> See external documentation.

new(Rows::integer(), Cols::integer(), Vgap::integer(), Hgap::integer()) -> wxFlexGridSizer()

> See external documentation.

addGrowableCol(This::wxFlexGridSizer(), Idx::integer()) -> ok

> Equivalent to **addGrowableCol(This, Idx, [])** .

addGrowableCol(This::wxFlexGridSizer(), Idx::integer(), Options::[Option]) -> ok

> Types:
> : 
>   Option = {proportion, integer()}

> See external documentation.

addGrowableRow(This::wxFlexGridSizer(), Idx::integer()) -> ok

> Equivalent to **addGrowableRow(This, Idx, [])** .

addGrowableRow(This::wxFlexGridSizer(), Idx::integer(), Options::[Option]) -> ok

> Types:
> : 
>   Option = {proportion, integer()}

> See external documentation.

getFlexibleDirection(This::wxFlexGridSizer()) -> integer()

> See external documentation.

getNonFlexibleGrowMode(This::wxFlexGridSizer()) -> WxFlexSizerGrowMode

> Types:
> : 
>   WxFlexSizerGrowMode = integer()

> See external documentation.  
> WxFlexSizerGrowMode is one of ?wxFLEX_GROWMODE_NONE | ?wxFLEX_GROWMODE_SPECIFIED | ?wxFLEX_GROWMODE_ALL

removeGrowableCol(This::wxFlexGridSizer(), Idx::integer()) -> ok

> See external documentation.

removeGrowableRow(This::wxFlexGridSizer(), Idx::integer()) -> ok

> See external documentation.

setFlexibleDirection(This::wxFlexGridSizer(), Direction::integer()) -> ok

> See external documentation.

setNonFlexibleGrowMode(This::wxFlexGridSizer(), Mode::WxFlexSizerGrowMode) -> ok

> Types:
> : 
>   WxFlexSizerGrowMode = integer()

> See external documentation.  
> WxFlexSizerGrowMode is one of ?wxFLEX_GROWMODE_NONE | ?wxFLEX_GROWMODE_SPECIFIED | ?wxFLEX_GROWMODE_ALL

destroy(This::wxFlexGridSizer()) -> ok

> Destroys this object, do not use object again

## Authors

<>