---
title: wxtextdataobject(3) - Linux man page
source: "https://linux.die.net/man/3/wxtextdataobject"
---

# wxtextdataobject(3) - Linux man page

## Name

wxTextDataObject - See external documentation: wxTextDataObject.

## Description

See external documentation: wxTextDataObject.

This class is derived (and can use functions) from:  
**wxDataObject**

## Data Types

> *wxTextDataObject()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxTextDataObject()

> Equivalent to **new([])** .

new(Options::[Option]) -> wxTextDataObject()

> Types:
> : 
>   Option = {text, string()}

> See external documentation.

getTextLength(This::wxTextDataObject()) -> integer()

> See external documentation.

getText(This::wxTextDataObject()) -> string()

> See external documentation.

setText(This::wxTextDataObject(), Text::string()) -> ok

> See external documentation.

destroy(This::wxTextDataObject()) -> ok

> Destroys this object, do not use object again

## Authors

<>