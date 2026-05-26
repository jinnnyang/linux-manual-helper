---
title: "delptype(3): delete element of ptype_list - Linux man page"
source: "https://linux.die.net/man/3/delptype"
---

# delptype(3) - Linux man page

## Name

delptype - delete an element of a **ptype_list**

## Synopsys

```
#include "mut.h"
ptype_list ∗delptype(pthead, type)
ptype_list ∗pthead;
long type;
```

## Parameters

*pthead*

Pointer to a **ptype** list

*type*

The pointer of this type is to be deleted.

## Description

**delptype** deletes the element of the **ptype_list** that has the type *type* in the list pointed to by *pthead* . The list consistency is maintained, and the element put back in the list of free blocks.

## Return Value

**delptype** returns a pointer to the new head of list if a *type* d pointer used to belong to the list. In most case, it has the value of *pthead* . If the *type* doesn't belong to the list, **NULL** is returned.

## Error

**"∗∗∗ mbk error ∗∗∗ delptype impossible : pthead = NULL"**

: The pointer to the head of list is **NULL** , and that clear that such a list can't be ran thru.

## Example

```
#include "mut.h"
#include "mph.h"
void delete_user(ptfig)
phfig_list ∗ptfig;
{
phins_list ∗i;
```

**for (i = ptfig->PHINS; i; i = i->NEXT)**

**i->USER = delptype(i->USER, PLACEABOX);**

**}**

## See Also

**mbk** (1), **[ptype](https://linux.die.net/man/3/ptype)** (3), **[addptype](https://linux.die.net/man/3/addptype)** (3), **[getptype](https://linux.die.net/man/3/getptype)** (3), **[freeptype](https://linux.die.net/man/3/freeptype)** (3).

## Referenced By

**[unflattenlofig](https://linux.die.net/man/3/unflattenlofig)** (3)