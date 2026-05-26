---
title: wxlistview(3) - Linux man page
source: "https://linux.die.net/man/3/wxlistview"
---

# wxlistview(3) - Linux man page

## Name

wxListView - See external documentation: wxListView.

## Description

See external documentation: wxListView.

This class is derived (and can use functions) from:  
**wxControl**  
**wxWindow**  
**wxEvtHandler**

## Data Types

> *wxListView()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

clearColumnImage(This::wxListView(), Col::integer()) -> ok

> See external documentation.

focus(This::wxListView(), Index::integer()) -> ok

> See external documentation.

getFirstSelected(This::wxListView()) -> integer()

> See external documentation.

getFocusedItem(This::wxListView()) -> integer()

> See external documentation.

getNextSelected(This::wxListView(), Item::integer()) -> integer()

> See external documentation.

isSelected(This::wxListView(), Index::integer()) -> bool()

> See external documentation.

select(This::wxListView(), N::integer()) -> ok

> Equivalent to **select(This, N, [])** .

select(This::wxListView(), N::integer(), Options::[Option]) -> ok

> Types:
> : 
>   Option = {on, bool()}

> See external documentation.

setColumnImage(This::wxListView(), Col::integer(), Image::integer()) -> ok

> See external documentation.

## Authors

<>