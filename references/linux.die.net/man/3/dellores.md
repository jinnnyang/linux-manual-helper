---
title: "dellores(3): delete logical resistor - Linux man page"
source: "https://linux.die.net/man/3/dellores"
---

# dellores(3) - Linux man page

## Name

dellores - delete a logical resistor

## Synopsys

```
#include "mlo.h"

int dellores(ptfig,ptres)
lofig_list ∗ptfig ;
lores_list ∗ptres ;
```

## Parameters

*ptfig*

Pointer to the figure in which the resistor should be deleted

*ptres*

Pointer to the resistor to be deleted.

## Description

**dellores** delete the resistor pointed to by *ptres* in the figure pointed to by *ptfig* . The list consistency is maintainded, and the space freed. The resistor connectors are also freed, since if the resistor disapear, no more connections can occur on it.

## Return Value

**dellores** returns **1** if the resistor has been deleted, **0** if the resistor pointer does not exists in the list.

## Example

```
#include "mlo.h"

char ∗was_existing(lofig_list ∗ptfig,lores_list ∗ptres)
{
  return dellores(ptfig,ptres) ? "you just killed it!" : "wasn't here anyway" ;
}
```

## See Also

**mbk** (1), **[lofig](https://linux.die.net/man/3/lofig)** (3), **[lores](https://linux.die.net/man/3/lores)** (3), **[addlores](https://linux.die.net/man/3/addlores)** (3).

## Referenced By

**[getlores](https://linux.die.net/man/3/getlores)** (3), **[setlores](https://linux.die.net/man/3/setlores)** (3)