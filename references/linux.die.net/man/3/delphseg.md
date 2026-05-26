---
title: "delphseg(3): delete physical segment - Linux man page"
source: "https://linux.die.net/man/3/delphseg"
---

# delphseg(3) - Linux man page

## Name

delphseg - delete a physical segment

## Synopsys

```
#include "mph.h"
int delphseg(ptfig, ptseg)
phfig_list ∗ptfig;
phseg_list ∗ptseg;
```

## Parameters

*ptfig*

Pointer to the figure in which the segment should be deleted

*ptseg*

Pointer to the segment to be deleted

## Description

**delphseg** delete the segment pointed to by *ptseg* in the figure pointed to by *ptfig* . The list consistency is maintainded, and the space freed.

## Return Value

**delphseg** returns **1** if the segment has been deleted, **0** if no such segment exists in the list.

## Example

```
#include "mph.h"
char ∗was_existing(ptfig, ptseg)
phfig_list ∗ptfig;
phseg_list ∗ptseg;
{
   /∗ if only one exists, it's this one ∗/
   return delphseg(ptfig, ptseg) ? "you just killed it!"
                                 : "wasn't here anyway";
}
```

## See Also

**mbk** (1), **[phfig](https://linux.die.net/man/3/phfig)** (3), **[phseg](https://linux.die.net/man/3/phseg)** (3), **[addphseg](https://linux.die.net/man/3/addphseg)** (3).