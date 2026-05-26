---
title: "wxmask(3): See external documentation: wxMask - Linux man page"
source: "https://linux.die.net/man/3/wxmask"
---

# wxmask(3) - Linux man page

## Name

wxMask - See external documentation: wxMask.

## Description

See external documentation: wxMask.

## Data Types

> *wxMask()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxMask()

> See external documentation.

new(Bitmap::wxBitmap() (see module wxBitmap)) -> wxMask()

> See external documentation.

new(Bitmap::wxBitmap() (see module wxBitmap), X::integer() | term()) -> wxMask()

> See external documentation.  
> Alternatives:
> 
> *new(Bitmap::wxBitmap:wxBitmap(), PaletteIndex::integer()) -> wxMask()*
> 
> *new(Bitmap::wxBitmap:wxBitmap(), Colour::wx:colour()) -> wxMask()*

create(This::wxMask(), Bitmap::wxBitmap() (see module wxBitmap)) -> bool()

> See external documentation.

create(This::wxMask(), Bitmap::wxBitmap() (see module wxBitmap), X::integer() | term()) -> bool()

> See external documentation.  
> Alternatives:
> 
> *create(This::wxMask(), Bitmap::wxBitmap:wxBitmap(), PaletteIndex::integer()) -> bool()*
> 
> *create(This::wxMask(), Bitmap::wxBitmap:wxBitmap(), Colour::wx:colour()) -> bool()*

destroy(This::wxMask()) -> ok

> Destroys this object, do not use object again

## Authors

<>