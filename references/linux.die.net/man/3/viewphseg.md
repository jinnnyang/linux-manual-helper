---
title: "viewphseg(3): elements of phseg_list - Linux man page"
source: "https://linux.die.net/man/3/viewphseg"
---

# viewphseg(3) - Linux man page

## Name

viewphseg - display elements of a **phseg_list**

## Synopsys

```
#include "mph.h"
void viewphseg(pt)
phseg_list ∗pt;
```

## Parameter

*pt*

Pointer to the **phseg** to be scaned

## Description

**viewphseg** scans all the primary elements of the **phseg_list** pointed to by *pt* , and displays a textual output of the data strcuture contents.  
Its use is mostly for debugging purposes, and educational ones, since the output is quite verbose, even if very easy to understand.

## Example

```
#include <stdio.h>
#include "mph.h"
void view_seg(ptfig)
phfig_list ∗ptfig;
{
phseg_list ∗seg;
```

**for (seg = ptfig->PHSEG; seg; seg = seg->NEXT)**

**viewphseg(seg);**

**}**

## See Also

**mbk** (1), **[phseg](https://linux.die.net/man/3/phseg)** (3), **[viewph](https://linux.die.net/man/3/viewph)** (3), **viewphfig** (3), **[viewphins](https://linux.die.net/man/3/viewphins)** (3), **[viewphref](https://linux.die.net/man/3/viewphref)** (3), **viewphvia** (3), **[viewphcon](https://linux.die.net/man/3/viewphcon)** (3).