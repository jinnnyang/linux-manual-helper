---
title: "dellotrs(3): delete logical transistor - Linux man page"
source: "https://linux.die.net/man/3/dellotrs"
---

# dellotrs(3) - Linux man page

## Name

dellotrs - delete a logical transistor

## Synopsys

```
#include "mlo.h"
int dellotrs(ptfig, pttrs)
lofig_list ∗ptfig;
lotrs_list ∗pttrs;
```

## Parameters

*ptfig*

Pointer to the figure in which the transistor should be deleted

*pttrs*

Pointer to the transistor to be deleted.

## Description

**dellotrs** delete the transistor pointed to by *pttrs* in the figure pointed to by *ptfig* . The list consistency is maintainded, and the space freed. The transistor connectors are also freed, since if the transistor disapear, no more connections can occur on it.

## Return Value

**dellotrs** returns **1** if the transistor has been deleted, **0** if the transistor pointer does nit exists in the list.

## Example

```
#include "mlo.h"
char ∗was_existing(ptfig, pttrs)
lofig_list ∗ptfig;
lotrs_list ∗pttrs;
{
   return dellotrs(ptfig, pttrs) ? "you just killed it!"
                                 : "wasn't here anyway";
}
```

## See Also

**mbk** (1), **[lofig](https://linux.die.net/man/3/lofig)** (3), **[lotrs](https://linux.die.net/man/3/lotrs)** (3), **[addlotrs](https://linux.die.net/man/3/addlotrs)** (3).