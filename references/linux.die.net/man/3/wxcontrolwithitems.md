---
title: wxcontrolwithitems(3) - Linux man page
source: "https://linux.die.net/man/3/wxcontrolwithitems"
---

# wxcontrolwithitems(3) - Linux man page

## Name

wxControlWithItems - See external documentation: wxControlWithItems.

## Description

See external documentation: wxControlWithItems.

This class is derived (and can use functions) from:  
**wxControl**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxControlWithItems()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

append(This::wxControlWithItems(), Item::string()) -> integer()

> See external documentation.

append(This::wxControlWithItems(), Item::string(), ClientData::term()) -> integer()

> See external documentation.

appendStrings(This::wxControlWithItems(), Strings::[[string()]]) -> ok

> See external documentation.

clear(This::wxControlWithItems()) -> ok

> See external documentation.

delete(This::wxControlWithItems(), N::integer()) -> ok

> See external documentation.

findString(This::wxControlWithItems(), S::string()) -> integer()

> Equivalent to **findString(This, S, [])** .

findString(This::wxControlWithItems(), S::string(), Options::[Option]) -> integer()

> Types:
> : 
>   Option = {bCase, bool()}

> See external documentation.

getClientData(This::wxControlWithItems(), N::integer()) -> term()

> See external documentation.

setClientData(This::wxControlWithItems(), N::integer(), ClientData::term()) -> ok

> See external documentation.

getCount(This::wxControlWithItems()) -> integer()

> See external documentation.

getSelection(This::wxControlWithItems()) -> integer()

> See external documentation.

getString(This::wxControlWithItems(), N::integer()) -> string()

> See external documentation.

getStringSelection(This::wxControlWithItems()) -> string()

> See external documentation.

insert(This::wxControlWithItems(), Item::string(), Pos::integer()) -> integer()

> See external documentation.

insert(This::wxControlWithItems(), Item::string(), Pos::integer(), ClientData::term()) -> integer()

> See external documentation.

isEmpty(This::wxControlWithItems()) -> bool()

> See external documentation.

select(This::wxControlWithItems(), N::integer()) -> ok

> See external documentation.

setSelection(This::wxControlWithItems(), N::integer()) -> ok

> See external documentation.

setString(This::wxControlWithItems(), N::integer(), S::string()) -> ok

> See external documentation.

setStringSelection(This::wxControlWithItems(), S::string()) -> bool()

> See external documentation.

## Authors

<>