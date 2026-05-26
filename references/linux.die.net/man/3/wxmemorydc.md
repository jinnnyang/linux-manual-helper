---
title: wxmemorydc(3) - Linux man page
source: "https://linux.die.net/man/3/wxmemorydc"
---

# wxmemorydc(3) - Linux man page

## Name

wxMemoryDC - See external documentation: wxMemoryDC.

## Description

See external documentation: wxMemoryDC.

This class is derived (and can use functions) from:  
**wxDC**

## Data Types

> *wxMemoryDC()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxMemoryDC()

> See external documentation.

new(Dc::wxDC() (see module wxDC) | wxBitmap() (see module wxBitmap)) -> wxMemoryDC()

> See external documentation.

selectObject(This::wxMemoryDC(), Bmp::wxBitmap() (see module wxBitmap)) -> ok

> See external documentation.

selectObjectAsSource(This::wxMemoryDC(), Bmp::wxBitmap() (see module wxBitmap)) -> ok

> See external documentation.

destroy(This::wxMemoryDC()) -> ok

> Destroys this object, do not use object again

## Authors

<>