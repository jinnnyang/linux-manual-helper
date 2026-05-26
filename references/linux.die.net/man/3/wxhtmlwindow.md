---
title: wxhtmlwindow(3) - Linux man page
source: "https://linux.die.net/man/3/wxhtmlwindow"
---

# wxhtmlwindow(3) - Linux man page

## Name

wxHtmlWindow - See external documentation: wxHtmlWindow.

## Description

See external documentation: wxHtmlWindow.

This class is derived (and can use functions) from:  
**wxScrolledWindow**  
**wxPanel**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxHtmlWindow()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxHtmlWindow()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow)) -> wxHtmlWindow()

> Equivalent to **new(Parent, [])** .

new(Parent::wxWindow() (see module wxWindow), Options::[Option]) -> wxHtmlWindow()

> Types:
> : 
>   Option = {id, integer()} | {pos, {X::integer(), Y::integer()}} | {size, {W::integer(), H::integer()}} | {style, integer()}

> See external documentation.

appendToPage(This::wxHtmlWindow(), Source::string()) -> bool()

> See external documentation.

getOpenedAnchor(This::wxHtmlWindow()) -> string()

> See external documentation.

getOpenedPage(This::wxHtmlWindow()) -> string()

> See external documentation.

getOpenedPageTitle(This::wxHtmlWindow()) -> string()

> See external documentation.

getRelatedFrame(This::wxHtmlWindow()) -> wxFrame() (see module wxFrame)

> See external documentation.

historyBack(This::wxHtmlWindow()) -> bool()

> See external documentation.

historyCanBack(This::wxHtmlWindow()) -> bool()

> See external documentation.

historyCanForward(This::wxHtmlWindow()) -> bool()

> See external documentation.

historyClear(This::wxHtmlWindow()) -> ok

> See external documentation.

historyForward(This::wxHtmlWindow()) -> bool()

> See external documentation.

loadFile(This::wxHtmlWindow(), Filename::string()) -> bool()

> See external documentation.

loadPage(This::wxHtmlWindow(), Location::string()) -> bool()

> See external documentation.

selectAll(This::wxHtmlWindow()) -> ok

> See external documentation.

selectionToText(This::wxHtmlWindow()) -> string()

> See external documentation.

selectLine(This::wxHtmlWindow(), Pos::{X::integer(), Y::integer()}) -> ok

> See external documentation.

selectWord(This::wxHtmlWindow(), Pos::{X::integer(), Y::integer()}) -> ok

> See external documentation.

setBorders(This::wxHtmlWindow(), B::integer()) -> ok

> See external documentation.

setFonts(This::wxHtmlWindow(), Normal_face::string(), Fixed_face::string()) -> ok

> Equivalent to **setFonts(This, Normal_face, Fixed_face, [])** .

setFonts(This::wxHtmlWindow(), Normal_face::string(), Fixed_face::string(), Options::[Option]) -> ok

> Types:
> : 
>   Option = {sizes, integer()}

> See external documentation.

setPage(This::wxHtmlWindow(), Source::string()) -> bool()

> See external documentation.

setRelatedFrame(This::wxHtmlWindow(), Frame::wxFrame() (see module wxFrame), Format::string()) -> ok

> See external documentation.

setRelatedStatusBar(This::wxHtmlWindow(), Bar::integer()) -> ok

> See external documentation.

toText(This::wxHtmlWindow()) -> string()

> See external documentation.

destroy(This::wxHtmlWindow()) -> ok

> Destroys this object, do not use object again

## Authors

<>