---
title: wxartprovider(3) - Linux man page
source: "https://linux.die.net/man/3/wxartprovider"
---

# wxartprovider(3) - Linux man page

## Name

wxArtProvider - See external documentation: wxArtProvider.

## Description

See external documentation: wxArtProvider.

## Data Types

> *wxArtProvider()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

getBitmap(Id::string()) -> wxBitmap() (see module wxBitmap)

> Equivalent to **getBitmap(Id, [])** .

getBitmap(Id::string(), Options::[Option]) -> wxBitmap() (see module wxBitmap)

> Types:
> : 
>   Option = {client, string()} | {size, {W::integer(), H::integer()}}

> See external documentation.

getIcon(Id::string()) -> wxIcon() (see module wxIcon)

> Equivalent to **getIcon(Id, [])** .

getIcon(Id::string(), Options::[Option]) -> wxIcon() (see module wxIcon)

> Types:
> : 
>   Option = {client, string()} | {size, {W::integer(), H::integer()}}

> See external documentation.

## Authors

<>