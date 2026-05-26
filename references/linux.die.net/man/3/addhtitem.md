---
title: "addhtitem(3): adds new item in hash table - Linux man page"
source: "https://linux.die.net/man/3/addhtitem"
---

# addhtitem(3) - Linux man page

## Name

addhtitem - adds a new item in a hash table.

## Synopsys

```
#include "mut.h"
void addhtitem(table, key, value)
ht ∗table;
void ∗key;
int value;
```

## Parameters

*table*

Hash table pointer

*key*

Key used by the hash coding function to add the item

*value*

Value associated with the key

## Description

**addhtitem()** adds a new item in the hash table pointed to by *table* . If the key already exists, the old value is changed to the new one. *Value* must be distinct from **EMPTYHT** and **DELETEHT** . The length of the table increases automatically when the length given in **addht()** leads to a performance shut down.

## Example

```
#include "mut.h"
#include "mlo.h"
void conHenter(h, ptfig)
ht ∗h;
lofig_list ∗ptfig;
{
locon_list ∗ptcon;
```

**/∗ since connector names are unique, add them without check ∗/**

**for (ptcon = p->LOCON; ptcon; ptcon = ptcon->NEXT)**

**addhtitem(h, ptcon->NAME, 0);**

**}**

## Errors

**"∗∗∗ mbk error ∗∗∗ addhtitem impossible : value is EMPTYHT or DELETEHT"**

: The values **EMPTYHT** , *-1* , and **DELETEHT** , *-2* , are reserved for internal use, sorry.

## Diagnostics

The value must be distinct from *-1* and *-2* .

## See Also

**mbk** (1), **[addht](https://linux.die.net/man/3/addht)** (3), **[delht](https://linux.die.net/man/3/delht)** (3), **[gethtitem](https://linux.die.net/man/3/gethtitem)** (3), **[sethtitem](https://linux.die.net/man/3/sethtitem)** (3), **[delhtitem](https://linux.die.net/man/3/delhtitem)** (3), **[viewht](https://linux.die.net/man/3/viewht)** (3).