---
title: wxfindreplacedialog(3) - Linux man page
source: "https://linux.die.net/man/3/wxfindreplacedialog"
---

# wxfindreplacedialog(3) - Linux man page

## Name

wxFindReplaceDialog - See external documentation: wxFindReplaceDialog.

## Description

See external documentation: wxFindReplaceDialog.

This class is derived (and can use functions) from:  
**wxDialog**  
**wxTopLevelWindow**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxFindReplaceDialog()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxFindReplaceDialog()

> See external documentation.

new(Parent::wxWindow() (see module wxWindow), Data::wxFindReplaceData() (see module wxFindReplaceData), Title::string()) -> wxFindReplaceDialog()

> Equivalent to **new(Parent, Data, Title, [])** .

new(Parent::wxWindow() (see module wxWindow), Data::wxFindReplaceData() (see module wxFindReplaceData), Title::string(), Options::[Option]) -> wxFindReplaceDialog()

> Types:
> : 
>   Option = {style, integer()}

> See external documentation.

create(This::wxFindReplaceDialog(), Parent::wxWindow() (see module wxWindow), Data::wxFindReplaceData() (see module wxFindReplaceData), Title::string()) -> bool()

> Equivalent to **create(This, Parent, Data, Title, [])** .

create(This::wxFindReplaceDialog(), Parent::wxWindow() (see module wxWindow), Data::wxFindReplaceData() (see module wxFindReplaceData), Title::string(), Options::[Option]) -> bool()

> Types:
> : 
>   Option = {style, integer()}

> See external documentation.

getData(This::wxFindReplaceDialog()) -> wxFindReplaceData() (see module wxFindReplaceData)

> See external documentation.

destroy(This::wxFindReplaceDialog()) -> ok

> Destroys this object, do not use object again

## Authors

<>