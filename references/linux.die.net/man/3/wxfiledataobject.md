---
title: wxfiledataobject(3) - Linux man page
source: "https://linux.die.net/man/3/wxfiledataobject"
---

# wxfiledataobject(3) - Linux man page

## Name

wxFileDataObject - See external documentation: wxFileDataObject.

## Description

See external documentation: wxFileDataObject.

This class is derived (and can use functions) from:  
**wxDataObject**

## Data Types

> *wxFileDataObject()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxFileDataObject()

> See external documentation.

addFile(This::wxFileDataObject(), Filename::string()) -> ok

> See external documentation.

getFilenames(This::wxFileDataObject()) -> [[string()]]

> See external documentation.

destroy(This::wxFileDataObject()) -> ok

> Destroys this object, do not use object again

## Authors

<>