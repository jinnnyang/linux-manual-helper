---
title: wxgridcellrenderer(3) - Linux man page
source: "https://linux.die.net/man/3/wxgridcellrenderer"
---

# wxgridcellrenderer(3) - Linux man page

## Name

wxGridCellRenderer - See external documentation: wxGridCellRenderer.

## Description

See external documentation: wxGridCellRenderer.

## Data Types

> *wxGridCellRenderer()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

draw(This::wxGridCellRenderer(), Grid::wxGrid() (see module wxGrid), Attr::wxGridCellAttr() (see module wxGridCellAttr), Dc::wxDC() (see module wxDC), Rect::{X::integer(), Y::integer(), W::integer(), H::integer()}, Row::integer(), Col::integer(), IsSelected::bool()) -> ok

> See external documentation.

getBestSize(This::wxGridCellRenderer(), Grid::wxGrid() (see module wxGrid), Attr::wxGridCellAttr() (see module wxGridCellAttr), Dc::wxDC() (see module wxDC), Row::integer(), Col::integer()) -> {W::integer(), H::integer()}

> See external documentation.

## Authors

<>