---
title: "dellosig(3): delete logical signal - Linux man page"
source: "https://linux.die.net/man/3/dellosig"
---

# dellosig(3) - Linux man page

## Name

dellosig - delete a logical signal

## Synopsys

```
#include "mlo.h"
int dellosig(ptfig, index)
lofig_list ∗ptfig;
long index;
```

## Parameters

*ptfig*

Pointer to the figure in which the signal should be deleted

*index*

Index of the signal to be deleted.

## Description

**dellosig** delete the signal that has *index* as *INDEX* in the figure pointed to by *ptfig* . The list consistency is maintainded, and the space freed.

## Return Value

**dellosig** returns **1** if the signal has been deleted, **0** if the signal index does not exists in the list.

## Example

```
#include "mlo.h"
char ∗was_existing(ptfig, index)
lofig_list ∗ptfig;
long index;
{
   return dellosig(ptfig, index) ? "you just killed it!"
                                 : "wasn't here anyway";
}
```

## See Also

**mbk** (1), **[lofig](https://linux.die.net/man/3/lofig)** (3), **[losig](https://linux.die.net/man/3/losig)** (3), **[addlosig](https://linux.die.net/man/3/addlosig)** (3), **[getlosig](https://linux.die.net/man/3/getlosig)** (3).

## Referenced By

**[givelosig](https://linux.die.net/man/3/givelosig)** (3), **[sortlosig](https://linux.die.net/man/3/sortlosig)** (3), **[unflattenlofig](https://linux.die.net/man/3/unflattenlofig)** (3)