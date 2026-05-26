---
title: "addphref(3): create physical reference - Linux man page"
source: "https://linux.die.net/man/3/addphref"
---

# addphref(3) - Linux man page

## Name

addphref - create a physical reference

## Synopsys

```
#include "mph.h"
phref_list ∗addphref(ptfig, type, name, x, y)
phfig_list ∗ptfig;
char ∗type;
char ∗name;
long x, y;
```

## Parameters

*ptfig*

Pointer to the figure in which the reference should be added

*type*

Reference type

*name*

Reference name

*x, y*

Coordinates of the center of the reference.

## Description

**addphref** creates a new reference whose center is at the given coordinates, and adds it to the list of references pointed to by *ptfig->PHREF* . The new reference is added in front of the list, and becomes itself the list head.  
The parameters *type* , *name* , *x* and *y* fill respectivly the *FIGNAME* , *NAME* , *XREF* and *YREF* fields of the *phref* structure.  
The *type* s may have any value, but only two type are now recognized by tools based upon mbk :

**"ref_con"**

for multi-access connectors

**"ref_ref"**

for cell programming
For details on the structure, see **[phref](https://linux.die.net/man/3/phref)** (3).

## Return Value

**addphref** returns a pointer to the newly created reference.

## Example

```
#include "mph.h"
phref_list ∗ref_dup(pfd, pfs) /∗ duplicate refs ∗/
phfig_list ∗pfd, ∗pfs;
{
phref_list ∗pr;
```

**for (pr = pfs->phref; pr != NULL; pr = pr->NEXT)**

**addphref(pfd, pr->FIGNAME, pr->NAME, pr->XREF, pr->YREF);**

**return pfd->PHREF;**

**}**

## See Also

**mbk** (1), **[phfig](https://linux.die.net/man/3/phfig)** (3), **[phref](https://linux.die.net/man/3/phref)** (3), **[getphref](https://linux.die.net/man/3/getphref)** (3), **[delphref](https://linux.die.net/man/3/delphref)** (3).