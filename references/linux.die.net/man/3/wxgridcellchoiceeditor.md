---
title: wxgridcellchoiceeditor(3) - Linux man page
source: "https://linux.die.net/man/3/wxgridcellchoiceeditor"
---

# wxgridcellchoiceeditor(3) - Linux man page

## Name

wxGridCellChoiceEditor - See external documentation: wxGridCellChoiceEditor.

## Description

See external documentation: wxGridCellChoiceEditor.

This class is derived (and can use functions) from:  
**wxGridCellEditor**

## Data Types

> *wxGridCellChoiceEditor()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new(Choices::[[string()]]) -> wxGridCellChoiceEditor()

> Equivalent to **new(Choices, [])** .

new(Choices::[[string()]], Options::[Option]) -> wxGridCellChoiceEditor()

> Types:
> : 
>   Option = {allowOthers, bool()}

> See external documentation.

setParameters(This::wxGridCellChoiceEditor(), Params::string()) -> ok

> See external documentation.

destroy(This::wxGridCellChoiceEditor()) -> ok

> Destroys this object, do not use object again

## Authors

<>