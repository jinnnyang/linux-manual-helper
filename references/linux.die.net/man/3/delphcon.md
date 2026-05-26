---
title: "delphcon(3): delete physical connector - Linux man page"
source: "https://linux.die.net/man/3/delphcon"
---

# delphcon(3) - Linux man page

## Name

delphcon - delete a physical connector

## Synopsys

```
#include "mph.h"
int delphcon(ptfig, ptcon)
phfig_list ∗ptfig;
phcon_list ∗ptcon;
```

## Parameters

*ptfig*

Pointer to the figure in which the connector should be deleted

*ptcon*

Pointer to the connector to be deleted.

## Description

**delphcon** delete the connector pointed to by *ptcon* in the figure pointed to by *ptfig* . The list and index consistency is maintainded, and the space freed.

## Return Value

**delphcon** returns **1** if the connector has been deleted, **0** if no such connector exists in the list.

## Example

```
#include "mph.h"
char ∗was_existing(ptfig, ptcon)
phfig_list ∗ptfig;
phcon_list ∗ptcon;
{
   /∗ if only one exists, it's this one ∗/
   return delphcon(ptfig, ptcon) ? "you just killed it!0
                                 : "wasn't here anyway0;
}
```

## See Also

**mbk** (1), **[phfig](https://linux.die.net/man/3/phfig)** (3), **[phcon](https://linux.die.net/man/3/phcon)** (3), **[addphcon](https://linux.die.net/man/3/addphcon)** (3), **[getphcon](https://linux.die.net/man/3/getphcon)** (3).