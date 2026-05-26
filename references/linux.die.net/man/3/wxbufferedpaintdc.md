---
title: wxbufferedpaintdc(3) - Linux man page
source: "https://linux.die.net/man/3/wxbufferedpaintdc"
---

# wxbufferedpaintdc(3) - Linux man page

## Name

wxBufferedPaintDC - See external documentation: wxBufferedPaintDC.

## Description

See external documentation: wxBufferedPaintDC.

This class is derived (and can use functions) from:  
**wxBufferedDC**  
**wxMemoryDC**  
**wxDC**

## Data Types

> *wxBufferedPaintDC()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new(Window::wxWindow() (see module wxWindow)) -> wxBufferedPaintDC()

> Equivalent to **new(Window, [])** .

new(Window::wxWindow() (see module wxWindow), X::term()) -> wxBufferedPaintDC()

> See external documentation.  
> Alternatives:
> 
> *new(Window::wxWindow:wxWindow(), Buffer::wxBitmap:wxBitmap()) -> new(Window,Buffer, [])*
> 
> *new(Window::wxWindow:wxWindow(), [Option]) -> wxBufferedPaintDC()*  
> Option = {style, integer()}

new(Window::wxWindow() (see module wxWindow), Buffer::wxBitmap() (see module wxBitmap), Options::[Option]) -> wxBufferedPaintDC()

> Types:
> : 
>   Option = {style, integer()}

> See external documentation.

destroy(This::wxBufferedPaintDC()) -> ok

> Destroys this object, do not use object again

## Authors

<>