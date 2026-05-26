---
title: wxcursor(3) - Linux man page
source: "https://linux.die.net/man/3/wxcursor"
---

# wxcursor(3) - Linux man page

## Name

wxCursor - See external documentation: wxCursor.

## Description

See external documentation: wxCursor.

This class is derived (and can use functions) from:  
**wxBitmap**

## Data Types

> *wxCursor()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxCursor()

> See external documentation.

new(X::integer() | term()) -> wxCursor()

> See external documentation.  
> Alternatives:
> 
> *new(CursorId::integer()) -> wxCursor()*
> 
> *new(Image::wxImage:wxImage()) -> wxCursor()*

new(Bits::binary(), Width::integer(), Height::integer()) -> wxCursor()

> Equivalent to **new(Bits, Width, Height, [])** .

new(Bits::binary(), Width::integer(), Height::integer(), Options::[Option]) -> wxCursor()

> Types:
> : 
>   Option = {hotSpotX, integer()} | {hotSpotY, integer()}

> See external documentation.

ok(This::wxCursor()) -> bool()

> See external documentation.

destroy(This::wxCursor()) -> ok

> Destroys this object, do not use object again

## Authors

<>