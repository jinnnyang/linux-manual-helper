---
title: append(3) - Linux man page
source: "https://linux.die.net/man/3/append"
---

# append(3) - Linux man page

## Name

append - append a **chain_list** to an other **chain_list**

## Synopsys

```
#include "mut.h"
chain_list ∗append(pt1, pt2)
```

**chain_list ∗pt1,∗pt2;**

## Parameters

*pt1*

Pointer to a **chain_list**

*pt2*

Pointer to a **chain_list**

## Description

**append** appends the contains of the **chain_list** pointed to by *pt2* at the end of the one pointed to by *pt1* .  
The lists consistency is warranted by the use of the adequat **add** *functions.*

## Return Value

**append** returns a pointer to the new head of list. If *pt1* is not **NULL** , it has the value of *pt1* , else it is *pt2* .

## Example

```
#include "mut.h"
#include "mlo.h"
void sig_names(s0, s1)
losig_list ∗s0, ∗s1;
{
```

**s0->NAMECHAIN = append(s0->NAMECHAIN, s1->NAMECHAIN);**

**}**

## See Also

**mbk** (1), **[chain](https://linux.die.net/man/3/chain)** (3).