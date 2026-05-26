---
title: wxgridcellattr(3) - Linux man page
source: "https://linux.die.net/man/3/wxgridcellattr"
---

# wxgridcellattr(3) - Linux man page

## Name

wxGridCellAttr - See external documentation: wxGridCellAttr.

## Description

See external documentation: wxGridCellAttr.

## Data Types

> *wxGridCellAttr()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

setTextColour(This::wxGridCellAttr(), ColText::colour() (see module wx)) -> ok

> See external documentation.

setBackgroundColour(This::wxGridCellAttr(), ColBack::colour() (see module wx)) -> ok

> See external documentation.

setFont(This::wxGridCellAttr(), Font::wxFont() (see module wxFont)) -> ok

> See external documentation.

setAlignment(This::wxGridCellAttr(), HAlign::integer(), VAlign::integer()) -> ok

> See external documentation.

setReadOnly(This::wxGridCellAttr()) -> ok

> Equivalent to **setReadOnly(This, [])** .

setReadOnly(This::wxGridCellAttr(), Options::[Option]) -> ok

> Types:
> : 
>   Option = {isReadOnly, bool()}

> See external documentation.

setRenderer(This::wxGridCellAttr(), Renderer::wxGridCellRenderer() (see module wxGridCellRenderer)) -> ok

> See external documentation.

setEditor(This::wxGridCellAttr(), Editor::wxGridCellEditor() (see module wxGridCellEditor)) -> ok

> See external documentation.

hasTextColour(This::wxGridCellAttr()) -> bool()

> See external documentation.

hasBackgroundColour(This::wxGridCellAttr()) -> bool()

> See external documentation.

hasFont(This::wxGridCellAttr()) -> bool()

> See external documentation.

hasAlignment(This::wxGridCellAttr()) -> bool()

> See external documentation.

hasRenderer(This::wxGridCellAttr()) -> bool()

> See external documentation.

hasEditor(This::wxGridCellAttr()) -> bool()

> See external documentation.

getTextColour(This::wxGridCellAttr()) -> colour() (see module wx)

> See external documentation.

getBackgroundColour(This::wxGridCellAttr()) -> colour() (see module wx)

> See external documentation.

getFont(This::wxGridCellAttr()) -> wxFont() (see module wxFont)

> See external documentation.

getAlignment(This::wxGridCellAttr()) -> {HAlign::integer(), VAlign::integer()}

> See external documentation.

getRenderer(This::wxGridCellAttr(), Grid::wxGrid() (see module wxGrid), Row::integer(), Col::integer()) -> wxGridCellRenderer() (see module wxGridCellRenderer)

> See external documentation.

getEditor(This::wxGridCellAttr(), Grid::wxGrid() (see module wxGrid), Row::integer(), Col::integer()) -> wxGridCellEditor() (see module wxGridCellEditor)

> See external documentation.

isReadOnly(This::wxGridCellAttr()) -> bool()

> See external documentation.

setDefAttr(This::wxGridCellAttr(), DefAttr::wxGridCellAttr()) -> ok

> See external documentation.

## Authors

<>