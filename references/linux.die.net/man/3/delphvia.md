---
title: "delphvia(3): delete physical via - Linux man page"
source: "https://linux.die.net/man/3/delphvia"
---

# delphvia(3) - Linux man page

## Name

delphvia - delete a physical via

## Synopsys

```
#include "mph.h"
int delphvia(ptfig, ptvia)
phfig_list ∗ptfig;
phvia_list ∗ptvia;
```

## Parameters

*ptfig*

Pointer to the figure in which the via should be deleted

*ptvia*

Pointer to the via to be deleted.

## Description

**delphvia** delete the via pointed to by *ptvia* in the figure pointed to by *ptfig* . The list consistency is maintainded, and the space freed.

## Return Value

**delphvia** returns **1** if the via has been deleted, **0** if no such via exists in the list.

## Example

```
#include "mph.h"
char ∗was_existing(ptfig, ptvia)
phfig_list ∗ptfig;
phvia_list ∗ptvia;
{
   /∗ if only one exists, it's this one ∗/
   return delphvia(ptfig, ptvia) ? "you just killed it!"
                                 : "wasn't here anyway";
}
```

## See Also

**mbk** (1), **[phfig](https://linux.die.net/man/3/phfig)** (3), **[phvia](https://linux.die.net/man/3/phvia)** (3), **[addphvia](https://linux.die.net/man/3/addphvia)** (3).