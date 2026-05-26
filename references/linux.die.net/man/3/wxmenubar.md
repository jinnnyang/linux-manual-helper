---
title: wxmenubar(3) - Linux man page
source: "https://linux.die.net/man/3/wxmenubar"
---

# wxmenubar(3) - Linux man page

## Name

wxMenuBar - See external documentation: wxMenuBar.

## Description

See external documentation: wxMenuBar.

This class is derived (and can use functions) from:  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxMenuBar()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxMenuBar()

> See external documentation.

new(Style::integer()) -> wxMenuBar()

> See external documentation.

append(This::wxMenuBar(), Menu::wxMenu() (see module wxMenu), Title::string()) -> bool()

> See external documentation.

check(This::wxMenuBar(), Itemid::integer(), Check::bool()) -> ok

> See external documentation.

enable(This::wxMenuBar()) -> bool()

> Equivalent to **enable(This, [])** .

enable(This::wxMenuBar(), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {enable, bool()}

> See external documentation.

enable(This::wxMenuBar(), Itemid::integer(), Enable::bool()) -> ok

> See external documentation.

enableTop(This::wxMenuBar(), Pos::integer(), Flag::bool()) -> ok

> See external documentation.

findMenu(This::wxMenuBar(), Title::string()) -> integer()

> See external documentation.

findMenuItem(This::wxMenuBar(), MenuString::string(), ItemString::string()) -> integer()

> See external documentation.

findItem(This::wxMenuBar(), Id::integer()) -> wxMenuItem() (see module wxMenuItem)

> See external documentation.

getHelpString(This::wxMenuBar(), Itemid::integer()) -> string()

> See external documentation.

getLabel(This::wxMenuBar()) -> string()

> See external documentation.

getLabel(This::wxMenuBar(), Itemid::integer()) -> string()

> See external documentation.

getLabelTop(This::wxMenuBar(), Pos::integer()) -> string()

> See external documentation.

getMenu(This::wxMenuBar(), Pos::integer()) -> wxMenu() (see module wxMenu)

> See external documentation.

getMenuCount(This::wxMenuBar()) -> integer()

> See external documentation.

insert(This::wxMenuBar(), Pos::integer(), Menu::wxMenu() (see module wxMenu), Title::string()) -> bool()

> See external documentation.

isChecked(This::wxMenuBar(), Itemid::integer()) -> bool()

> See external documentation.

isEnabled(This::wxMenuBar()) -> bool()

> See external documentation.

isEnabled(This::wxMenuBar(), Itemid::integer()) -> bool()

> See external documentation.

remove(This::wxMenuBar(), Pos::integer()) -> wxMenu() (see module wxMenu)

> See external documentation.

replace(This::wxMenuBar(), Pos::integer(), Menu::wxMenu() (see module wxMenu), Title::string()) -> wxMenu() (see module wxMenu)

> See external documentation.

setHelpString(This::wxMenuBar(), Itemid::integer(), HelpString::string()) -> ok

> See external documentation.

setLabel(This::wxMenuBar(), S::string()) -> ok

> See external documentation.

setLabel(This::wxMenuBar(), Itemid::integer(), Label::string()) -> ok

> See external documentation.

setLabelTop(This::wxMenuBar(), Pos::integer(), Label::string()) -> ok

> See external documentation.

destroy(This::wxMenuBar()) -> ok

> Destroys this object, do not use object again

## Authors

<>