---
title: wxbitmapdataobject(3) - Linux man page
source: "https://linux.die.net/man/3/wxbitmapdataobject"
---

# wxbitmapdataobject(3) - Linux man page

## Name

wxBitmapDataObject - See external documentation: wxBitmapDataObject.

## Description

See external documentation: wxBitmapDataObject.

This class is derived (and can use functions) from:  
**wxDataObject**

## Data Types

> *wxBitmapDataObject()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxBitmapDataObject()

> Equivalent to **new([])** .

new(X::term()) -> wxBitmapDataObject()

> See external documentation.  
> Alternatives:
> 
> *new([Option]) -> wxBitmapDataObject()*  
> Option = {bitmap, wxBitmap:wxBitmap()}
> 
> *new(Bitmap::wxBitmap:wxBitmap()) -> wxBitmapDataObject()*

getBitmap(This::wxBitmapDataObject()) -> wxBitmap() (see module wxBitmap)

> See external documentation.

setBitmap(This::wxBitmapDataObject(), Bitmap::wxBitmap() (see module wxBitmap)) -> ok

> See external documentation.

destroy(This::wxBitmapDataObject()) -> ok

> Destroys this object, do not use object again

## Authors

<>