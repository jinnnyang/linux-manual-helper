---
title: "addnum(3): create num/add it to list - Linux man page"
source: "https://linux.die.net/man/3/addnum"
---

# addnum(3) - Linux man page

## Name

addnum - create a **num** and add it to a list

## Synopsys

```
#include "mut.h"
num_list ∗addnum(ptnum, data)
num_list ∗ptnum;
long data;
```

## Parameters

*ptnum*

Pointer to a **num_list**

*data*

Value of the data

## Description

**addnum** creates a new **num** element and adds it to the front of the list pointed to by *ptnum* , and becomes itself the list head.  
The *data* fills the *DATA* field of the **num** strucutre. For details on the structure, see **[num](https://linux.die.net/man/3/num)** (3).

## Return Value

**addnum** returns a pointer to the new head of list.

## Example

```
#include "mut.h"
#include "mlo.h"
void count(pn)
num_list ∗pn;
{
num_list ∗c = NULL; /∗ initialized for regularity ∗/
```

**while (pt) {**

**if (pt->TYPE == EXTERNAL)**

**c = addnum(c, (void ∗)pt)**

**pt = pt->NEXT;**

**}**

**return c;**

**}**

## See Also

**mbk** (1), **[num](https://linux.die.net/man/3/num)** (3), **[freenum](https://linux.die.net/man/3/freenum)** (3).

## Referenced By

**[delnum](https://linux.die.net/man/3/delnum)** (3)