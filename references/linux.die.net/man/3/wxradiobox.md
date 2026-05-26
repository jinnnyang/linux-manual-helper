---
title: wxradiobox(3) - Linux man page
source: "https://linux.die.net/man/3/wxradiobox"
---

# wxradiobox(3) - Linux man page

## Name

wxRadioBox - See external documentation: wxRadioBox.

## Description

See external documentation: wxRadioBox.

This class is derived (and can use functions) from:  
**wxControl**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxRadioBox()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Title::string(), Pos::{X::integer(), Y::integer()}, Size::{W::integer(), H::integer()}, Choices::[[string()]]) -> wxRadioBox()

> Equivalent to **new(Parent, Id, Title, Pos, Size, Choices, [])** .

new(Parent::wxWindow() (see module wxWindow), Id::integer(), Title::string(), Pos::{X::integer(), Y::integer()}, Size::{W::integer(), H::integer()}, Choices::[[string()]], Options::[Option]) -> wxRadioBox()

> Types:
> : 
>   Option = {majorDim, integer()} | {style, integer()} | {val, wx() (see module wx)}

> See external documentation.

create(This::wxRadioBox(), Parent::wxWindow() (see module wxWindow), Id::integer(), Title::string(), Pos::{X::integer(), Y::integer()}, Size::{W::integer(), H::integer()}, Choices::[[string()]]) -> bool()

> Equivalent to **create(This, Parent, Id, Title, Pos, Size, Choices, [])** .

create(This::wxRadioBox(), Parent::wxWindow() (see module wxWindow), Id::integer(), Title::string(), Pos::{X::integer(), Y::integer()}, Size::{W::integer(), H::integer()}, Choices::[[string()]], Options::[Option]) -> bool()

> Types:
> : 
>   Option = {majorDim, integer()} | {style, integer()} | {val, wx() (see module wx)}

> See external documentation.

enable(This::wxRadioBox()) -> bool()

> Equivalent to **enable(This, [])** .

enable(This::wxRadioBox(), X::integer() | term()) -> bool()

> See external documentation.  
> Alternatives:
> 
> *enable(This::wxRadioBox(), N::integer()) -> enable(This,N, [])*
> 
> *enable(This::wxRadioBox(), [Option]) -> bool()*  
> Option = {enable, bool()}

enable(This::wxRadioBox(), N::integer(), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {enable, bool()}

> See external documentation.

getSelection(This::wxRadioBox()) -> integer()

> See external documentation.

getString(This::wxRadioBox(), N::integer()) -> string()

> See external documentation.

setSelection(This::wxRadioBox(), N::integer()) -> ok

> See external documentation.

show(This::wxRadioBox()) -> bool()

> Equivalent to **show(This, [])** .

show(This::wxRadioBox(), X::integer() | term()) -> bool()

> See external documentation.  
> Alternatives:
> 
> *show(This::wxRadioBox(), N::integer()) -> show(This,N, [])*
> 
> *show(This::wxRadioBox(), [Option]) -> bool()*  
> Option = {show, bool()}

show(This::wxRadioBox(), N::integer(), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {show, bool()}

> See external documentation.

getColumnCount(This::wxRadioBox()) -> integer()

> See external documentation.

getItemHelpText(This::wxRadioBox(), N::integer()) -> string()

> See external documentation.

getItemToolTip(This::wxRadioBox(), Item::integer()) -> wxToolTip() (see module wxToolTip)

> See external documentation.

getItemFromPoint(This::wxRadioBox(), Pt::{X::integer(), Y::integer()}) -> integer()

> See external documentation.

getRowCount(This::wxRadioBox()) -> integer()

> See external documentation.

isItemEnabled(This::wxRadioBox(), N::integer()) -> bool()

> See external documentation.

isItemShown(This::wxRadioBox(), N::integer()) -> bool()

> See external documentation.

setItemHelpText(This::wxRadioBox(), N::integer(), HelpText::string()) -> ok

> See external documentation.

setItemToolTip(This::wxRadioBox(), Item::integer(), Text::string()) -> ok

> See external documentation.

destroy(This::wxRadioBox()) -> ok

> Destroys this object, do not use object again

## Authors

<>