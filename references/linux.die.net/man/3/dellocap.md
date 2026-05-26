---
title: "dellocap(3): delete logical capacitor - Linux man page"
source: "https://linux.die.net/man/3/dellocap"
---

# dellocap(3) - Linux man page

## Name

dellocap - delete a logical capacitor

## Synopsys

```
#include "mlo.h"

int dellocap(ptfig,ptcap)
lofig_list ∗ptfig ;
locap_list ∗ptcap ;
```

## Parameters

*ptfig*

Pointer to the figure in which the capacitor should be deleted

*ptcap*

Pointer to the capacitor to be deleted.

## Description

**dellocap** delete the capacitor pointed to by *ptcap* in the figure pointed to by *ptfig* . The list consistency is maintainded, and the space freed. The capacitor connectors are also freed, since if the capacitor disapear, no more connections can occur on it.

## Return Value

**dellocap** returns **1** if the capacitor has been deleted, **0** if the capacitor pointer does not exists in the list.

## Example

```
#include "mlo.h"

char ∗was_existing(lofig_list ∗ptfig,locap_list ∗ptcap)
{
  return dellocap(ptfig,ptcap) ? "you just killed it!" : "wasn't here anyway" ;
}
```

## See Also

**mbk** (1), **[lofig](https://linux.die.net/man/3/lofig)** (3), **[locap](https://linux.die.net/man/3/locap)** (3), **[addlocap](https://linux.die.net/man/3/addlocap)** (3).

## Referenced By

**[getlocap](https://linux.die.net/man/3/getlocap)** (3), **[setlocap](https://linux.die.net/man/3/setlocap)** (3)