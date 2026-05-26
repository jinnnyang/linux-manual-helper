---
title: wxtoplevelwindow(3) - Linux man page
source: "https://linux.die.net/man/3/wxtoplevelwindow"
---

# wxtoplevelwindow(3) - Linux man page

## Name

wxTopLevelWindow - See external documentation: wxTopLevelWindow.

## Description

See external documentation: wxTopLevelWindow.

This class is derived (and can use functions) from:  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxTopLevelWindow()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

getIcon(This::wxTopLevelWindow()) -> wxIcon() (see module wxIcon)

> See external documentation.

getIcons(This::wxTopLevelWindow()) -> wxIconBundle() (see module wxIconBundle)

> See external documentation.

getTitle(This::wxTopLevelWindow()) -> string()

> See external documentation.

isActive(This::wxTopLevelWindow()) -> bool()

> See external documentation.

iconize(This::wxTopLevelWindow()) -> ok

> Equivalent to **iconize(This, [])** .

iconize(This::wxTopLevelWindow(), Options::[Option]) -> ok

> Types:
> : 
>   Option = {iconize, bool()}

> See external documentation.

isFullScreen(This::wxTopLevelWindow()) -> bool()

> See external documentation.

isIconized(This::wxTopLevelWindow()) -> bool()

> See external documentation.

isMaximized(This::wxTopLevelWindow()) -> bool()

> See external documentation.

maximize(This::wxTopLevelWindow()) -> ok

> Equivalent to **maximize(This, [])** .

maximize(This::wxTopLevelWindow(), Options::[Option]) -> ok

> Types:
> : 
>   Option = {maximize, bool()}

> See external documentation.

requestUserAttention(This::wxTopLevelWindow()) -> ok

> Equivalent to **requestUserAttention(This, [])** .

requestUserAttention(This::wxTopLevelWindow(), Options::[Option]) -> ok

> Types:
> : 
>   Option = {flags, integer()}

> See external documentation.

setIcon(This::wxTopLevelWindow(), Icon::wxIcon() (see module wxIcon)) -> ok

> See external documentation.

setIcons(This::wxTopLevelWindow(), Icons::wxIconBundle() (see module wxIconBundle)) -> ok

> See external documentation.

centerOnScreen(This::wxTopLevelWindow()) -> ok

> Equivalent to **centerOnScreen(This, [])** .

centerOnScreen(This::wxTopLevelWindow(), Options::[Option]) -> ok

> Types:
> : 
>   Option = {dir, integer()}

> See external documentation.

centreOnScreen(This::wxTopLevelWindow()) -> ok

> Equivalent to **centreOnScreen(This, [])** .

centreOnScreen(This::wxTopLevelWindow(), Options::[Option]) -> ok

> Types:
> : 
>   Option = {dir, integer()}

> See external documentation.

setShape(This::wxTopLevelWindow(), Region::wxRegion() (see module wxRegion)) -> bool()

> See external documentation.

setTitle(This::wxTopLevelWindow(), Title::string()) -> ok

> See external documentation.

showFullScreen(This::wxTopLevelWindow(), Show::bool()) -> bool()

> Equivalent to **showFullScreen(This, Show, [])** .

showFullScreen(This::wxTopLevelWindow(), Show::bool(), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {style, integer()}

> See external documentation.

## Authors

<>