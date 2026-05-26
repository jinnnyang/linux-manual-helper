---
title: "viewphref(3): elements of phref_list - Linux man page"
source: "https://linux.die.net/man/3/viewphref"
---

# viewphref(3) - Linux man page

## Name

viewphref - display elements of a **phref_list**

## Synopsys

```
#include "mph.h"
void viewphref(pt)
phref_list ∗pt;
```

## Parameter

*pt*

Pointer to the **phref** to be scaned

## Description

**viewphref** scans all the primary elements of the **phref_list** pointed to by *pt* , and displays a textual output of the data strcuture contents.  
Its use is mostly for debugging purposes, and educational ones, since the output is quite verbose, even if very easy to understand.

## Example

```
#include <stdio.h>
#include "mph.h"
void view_ref(ptfig)
phfig_list ∗ptfig;
{
phref_list ∗ref;
```

**for (ref = ptfig->PHREF; ref; ref = ref->NEXT)**

**viewphref(ref);**

**}**

## See Also

**mbk** (1), **[phref](https://linux.die.net/man/3/phref)** (3), **[viewph](https://linux.die.net/man/3/viewph)** (3), **viewphfig** (3), **[viewphseg](https://linux.die.net/man/3/viewphseg)** (3), **[viewphins](https://linux.die.net/man/3/viewphins)** (3), **viewphvia** (3), **[viewphcon](https://linux.die.net/man/3/viewphcon)** (3).