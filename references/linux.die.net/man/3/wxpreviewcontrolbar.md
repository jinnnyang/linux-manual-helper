---
title: wxpreviewcontrolbar(3) - Linux man page
source: "https://linux.die.net/man/3/wxpreviewcontrolbar"
---

# wxpreviewcontrolbar(3) - Linux man page

## Name

wxPreviewControlBar - See external documentation: wxPreviewControlBar.

## Description

See external documentation: wxPreviewControlBar.

This class is derived (and can use functions) from:  
**wxPanel**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxPreviewControlBar()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new(Preview::wxPrintPreview() (see module wxPrintPreview), Buttons::integer(), Parent::wxWindow() (see module wxWindow)) -> wxPreviewControlBar()

> Equivalent to **new(Preview, Buttons, Parent, [])** .

new(Preview::wxPrintPreview() (see module wxPrintPreview), Buttons::integer(), Parent::wxWindow() (see module wxWindow), Options::[Option]) -> wxPreviewControlBar()

> Types:
> : 
>   Option = {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()}

> See external documentation.

createButtons(This::wxPreviewControlBar()) -> ok

> See external documentation.

getPrintPreview(This::wxPreviewControlBar()) -> wxPrintPreview() (see module wxPrintPreview)

> See external documentation.

getZoomControl(This::wxPreviewControlBar()) -> integer()

> See external documentation.

setZoomControl(This::wxPreviewControlBar(), Zoom::integer()) -> ok

> See external documentation.

destroy(This::wxPreviewControlBar()) -> ok

> Destroys this object, do not use object again

## Authors

<>