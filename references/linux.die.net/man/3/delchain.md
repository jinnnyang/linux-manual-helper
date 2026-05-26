---
title: "delchain(3): delete element of chain_list - Linux man page"
source: "https://linux.die.net/man/3/delchain"
---

# delchain(3) - Linux man page

## Name

delchain - delete an element of a **chain_list**

## Synopsys

```
#include "mut.h"
chain_list ∗delchain(pthead, ptdel)
chain_list ∗pthead;
chain_list ∗ptdel;
```

## Parameters

*pthead*

Pointer to a **chain** list

*ptdel*

Pointer to the element to be deleted.

## Description

**delchain** deletes the element of the **chain_list** pointed to by *ptdel* in the list pointed to by *pthead* . The list consistency is maintainded, and the element put back in the list of free blocks.

## Return Value

**delchain** returns a pointer to the new head of list if the *ptdel* pointer used to belong to the list. In most case, it has the value of *pthead* . If the pointer doesn't belong to the list, **NULL** is returned.

## Error

**"∗∗∗ mbk error ∗∗∗ delchain impossible : pointer NULL"**

: At least one of the arguments are pointing to **NULL** , and that clear that such a pointer can't be deleted, or used for freeing.

## Example

```
#include "mut.h"
void delete_match(c0, c1)
chain_list ∗c0, ∗c1;
{
chain_list ∗t0, ∗t1, ∗next;
```

**for (t0 = c0; t0; t0 = next)**

**for (t1 = c1; t1; t1 = t1->NEXT)**

**if (t1->DATA == t0->DATA)**

**next = delchain(c0, t0);**

**}**

## See Also

**mbk** (1), **[chain](https://linux.die.net/man/3/chain)** (3), **[addchain](https://linux.die.net/man/3/addchain)** (3), **[freechain](https://linux.die.net/man/3/freechain)** (3).